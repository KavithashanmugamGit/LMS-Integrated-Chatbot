using LMS.Data;
using Microsoft.AspNetCore.Identity;
using Microsoft.AspNetCore.Mvc.RazorPages;
using Microsoft.EntityFrameworkCore;

namespace LMS.Pages
{
    public class DashboardModel : PageModel
    {
        private readonly UserManager<IdentityUser> _userManager;
        private readonly ApplicationDbContext _db;

        public DashboardModel(UserManager<IdentityUser> userManager, ApplicationDbContext db)
        {
            _userManager = userManager;
            _db = db;
        }

        public IdentityUser CurrentUser { get; set; }
        public List<Course> Courses { get; set; } = new List<Course>();

        public async Task OnGetAsync()
        {
            CurrentUser = await _userManager.GetUserAsync(User);

            if (CurrentUser != null)
            {
                // Fetch courses assigned to the logged-in user
                Courses = await _db.Courses
                    .Where(c => c.UserId == CurrentUser.Id)
                    .ToListAsync();
            }
        }
    }
}
