using LMS.Data;
using Microsoft.AspNetCore.Identity;
using Microsoft.EntityFrameworkCore;

var builder = WebApplication.CreateBuilder(args);

// Add services
var connectionString = builder.Configuration.GetConnectionString("DefaultConnection")
    ?? throw new InvalidOperationException("Connection string 'DefaultConnection' not found.");
builder.Services.AddDbContext<ApplicationDbContext>(options =>
    options.UseSqlServer(connectionString));
builder.Services.AddDatabaseDeveloperPageExceptionFilter();

builder.Services.AddDefaultIdentity<IdentityUser>(options =>
{
    options.SignIn.RequireConfirmedAccount = false;

    // Allow weak passwords for testing
    options.Password.RequireDigit = false;
    options.Password.RequireLowercase = false;
    options.Password.RequireNonAlphanumeric = false;
    options.Password.RequireUppercase = false;
    options.Password.RequiredLength = 3;
})
.AddEntityFrameworkStores<ApplicationDbContext>();

builder.Services.AddRazorPages();

var app = builder.Build();

using (var scope = app.Services.CreateScope())
{
    var services = scope.ServiceProvider;
    var userManager = services.GetRequiredService<UserManager<IdentityUser>>();
    var db = services.GetRequiredService<ApplicationDbContext>();

  
    var usersToCreate = new List<(string UserName, string Email, string Password)>
    {
        ("Kavitha", "kavitha@example.com", "123"),
        ("Aisha", "aisha@example.com", "Aisha123!"),
        ("Student", "student@example.com", "Student123!")
    };

    // Store created users in dictionary for course assignment
    var createdUsers = new Dictionary<string, IdentityUser>();

    foreach (var (userName, email, password) in usersToCreate)
    {
        var user = await userManager.FindByNameAsync(userName);
        if (user == null)
        {
            var newUser = new IdentityUser
            {
                UserName = userName,
                Email = email,
                EmailConfirmed = true
            };
            var result = await userManager.CreateAsync(newUser, password);
            if (!result.Succeeded)
            {
                foreach (var error in result.Errors)
                {
                    Console.WriteLine($"Error creating {userName}: {error.Description}");
                }
            }
            else
            {
                Console.WriteLine($"User {userName} created successfully.");
                createdUsers[userName] = newUser;
            }
        }
        else
        {
            createdUsers[userName] = user; // user already exists
        }
    }

    // 🔹 Seed courses for each user
    if (createdUsers.ContainsKey("Kavitha"))
    {
        var kavitha = createdUsers["Kavitha"];
        if (!db.Courses.Any(c => c.UserId == kavitha.Id))
        {
            db.Courses.AddRange(
                new Course { Title = "Unit 5: Data Modelling", ImageUrl = "/images/datamodelling.png", UserId = kavitha.Id },
                new Course { Title = "Unit 9: IT Project Management", ImageUrl = "/images/ITProjectmanagement.png", UserId = kavitha.Id }
            );
            await db.SaveChangesAsync();
        }
    }

    if (createdUsers.ContainsKey("Aisha"))
    {
        var aisha = createdUsers["Aisha"];
        if (!db.Courses.Any(c => c.UserId == aisha.Id))
        {
            db.Courses.AddRange(
                new Course { Title = "Unit 4: Programming", ImageUrl = "/images/programming.png", UserId = aisha.Id }
            );
            await db.SaveChangesAsync();
        }
    }

    if (createdUsers.ContainsKey("Student"))
    {
        var student = createdUsers["Student"];
        if (!db.Courses.Any(c => c.UserId == student.Id))
        {
            db.Courses.AddRange(
                new Course { Title = "Unit 1: IT Systems", ImageUrl = "/images/itsystems.png", UserId = student.Id },
                new Course { Title = "Unit 2: Database Design", ImageUrl = "/images/databasedesign.png", UserId = student.Id }
            );
            await db.SaveChangesAsync();
        }
    }
}

// Middleware
if (app.Environment.IsDevelopment())
{
    app.UseMigrationsEndPoint();
}
else
{
    app.UseExceptionHandler("/Error");
    app.UseHsts();
}

app.UseHttpsRedirection();
app.UseStaticFiles();

app.UseRouting();

app.UseAuthentication();
app.UseAuthorization();

app.MapRazorPages();

app.Run();
