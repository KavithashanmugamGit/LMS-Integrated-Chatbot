using Microsoft.AspNetCore.Identity;

namespace LMS.Data
{
    public class Course
    {
        public int Id { get; set; }   // Primary Key

        public string Title { get; set; }   // e.g., "Unit 5: Data Modelling"

        public string ImageUrl { get; set; }   // e.g., "/images/datamodelling.png"

        // Relation with IdentityUser (who owns this course)
        public string UserId { get; set; }
        public IdentityUser User { get; set; }
    }
}
