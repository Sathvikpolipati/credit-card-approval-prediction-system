document.addEventListener("DOMContentLoaded", function () {
    const employmentStatusSelect = document.getElementById("EMPLOYMENT_STATUS");
    const yearsEmployedGroup = document.getElementById("yearsEmployedGroup");
    const yearsEmployedInput = document.getElementById("Years_Employed");
    const creditForm = document.getElementById("creditForm");
    const submitBtn = document.getElementById("submitBtn");
    const ageInput = document.getElementById("Age");
    const childrenInput = document.getElementById("CNT_CHILDREN");
    const famMembersInput = document.getElementById("CNT_FAM_MEMBERS");

    // 1. Dynamic Toggle for Employment Status
    if (employmentStatusSelect && yearsEmployedGroup) {
        function toggleYearsEmployed() {
            if (employmentStatusSelect.value === "Unemployed") {
                yearsEmployedGroup.style.display = "none";
                yearsEmployedInput.value = "0";
                yearsEmployedInput.required = false;
            } else {
                yearsEmployedGroup.style.display = "flex";
                yearsEmployedInput.required = true;
            }
        }

        // Initialize state
        toggleYearsEmployed();

        // Listen for changes
        employmentStatusSelect.addEventListener("change", toggleYearsEmployed);
    }

    // 2. Client-Side Input Validations
    if (creditForm) {
        creditForm.addEventListener("submit", function (e) {
            let isValid = true;
            const age = parseFloat(ageInput.value);
            const yearsEmployed = parseFloat(yearsEmployedInput.value);
            const children = parseInt(childrenInput.value);
            const famMembers = parseInt(famMembersInput.value);

            // Validation: Age Limit
            if (age < 18 || age > 100) {
                alert("Applicant must be between 18 and 100 years of age.");
                isValid = false;
            }

            // Validation: Employment duration vs Age
            if (employmentStatusSelect.value === "Employed" && yearsEmployed > (age - 16)) {
                alert("Years of employment cannot exceed the applicant's working age range (Age - 16).");
                isValid = false;
            }

            // Validation: Children vs Family Members
            if (children >= famMembers) {
                alert("Number of children must be less than the total family size.");
                isValid = false;
            }

            if (!isValid) {
                e.preventDefault();
                return;
            }

            // 3. Set loading state on submit button
            if (submitBtn) {
                submitBtn.disabled = true;
                submitBtn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Running Risk Assessment...';
                submitBtn.style.opacity = "0.75";
            }
        });
    }
});
