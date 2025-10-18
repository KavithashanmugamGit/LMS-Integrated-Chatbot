using Microsoft.AspNetCore.Mvc;
using Microsoft.AspNetCore.Mvc.RazorPages;

namespace LMS.Pages
{
    public class ContactModel : PageModel
    {
        [BindProperty]
        public string Name { get; set; }

        [BindProperty]
        public string Email { get; set; }

        public string StatusMessage { get; set; }

        public void OnGet()
        {
            StatusMessage = string.Empty;
        }

        public void OnPost()
        {
            // Here you can save/process the form data if needed

            // Show the success message
            StatusMessage = "Your message is received. We will reach you soon.";

            // Optionally, clear form fields
            Name = string.Empty;
            Email = string.Empty;
        }
    }
}


