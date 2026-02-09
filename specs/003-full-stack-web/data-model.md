# Data Model: Full-Stack AI Todo Web Application

## Entity: User

### Fields
- **id** (UUID, Primary Key)
  - Auto-generated UUID
  - Unique identifier for the user
- **email** (varchar, unique, indexed)
  - User's email address
  - Used for authentication
  - Must be unique across all users
- **password_hash** (text)
  - BCrypt hashed password
  - Never store plain text passwords
- **full_name** (varchar, required)
  - User's full name
  - Displayed in the application
- **role** (enum: 'user', 'admin')
  - User's role in the system
  - Determines access permissions
- **avatar_url** (text, optional)
  - URL to user's profile picture
  - Nullable field
- **is_active** (boolean, default: true)
  - Whether the account is active
  - Allows deactivation without deletion
- **created_at** (timestamp, auto-generated)
  - When the account was created
  - Automatically set on creation

### Relationships
- **Tasks** (one-to-many)
  - A user can have many tasks
  - Foreign key: tasks.owner_id → users.id

### Validation Rules
- Email must be a valid email format
- Password must be at least 8 characters when setting
- Role must be either 'user' or 'admin'
- full_name cannot be empty
- email must be unique across all users

## Entity: Task

### Fields
- **id** (UUID, Primary Key)
  - Auto-generated UUID
  - Unique identifier for the task
- **title** (varchar, required)
  - Title of the task
  - Brief description of what needs to be done
- **description** (text, optional)
  - Detailed description of the task
  - Nullable field for extended information
- **category** (varchar, required)
  - Category or tag for the task
  - Helps with organization and filtering
- **priority** (varchar, required)
  - Priority level of the task
  - Values: 'low', 'medium', 'high', 'urgent'
- **completed** (boolean, default: false)
  - Whether the task is completed
  - Allows tracking of task status
- **owner_id** (UUID, Foreign Key)
  - Reference to the user who owns the task
  - Links to users.id
- **created_at** (timestamp, auto-generated)
  - When the task was created
  - Automatically set on creation

### Relationships
- **Owner** (many-to-one)
  - A task belongs to one user
  - Foreign key: tasks.owner_id → users.id

### Validation Rules
- Title cannot be empty
- Category cannot be empty
- Priority must be one of: 'low', 'medium', 'high', 'urgent'
- Owner must be a valid user
- Only the owner can modify/delete the task
- Description can be empty but not exceed 1000 characters

## Entity: Session (Conceptual)

### Notes
- Sessions are managed through JWT tokens
- Access tokens expire in 15 minutes
- Refresh tokens expire in 7 days
- Tokens are stored in HTTP-only cookies
- No database table needed for session storage

## Indexes

### Users Table
- **Primary Key**: id (UUID)
- **Unique Index**: email
- **Regular Index**: created_at

### Tasks Table
- **Primary Key**: id (UUID)
- **Foreign Key Index**: owner_id
- **Regular Index**: completed, created_at
- **Composite Index**: owner_id + completed for efficient filtering

## State Transitions

### Task State Transitions
- **Created**: When a new task is added
- **Updated**: When any field except completion status changes
- **Completed**: When completed field changes to true
- **Reopened**: When completed field changes to false
- **Deleted**: When task is removed (soft delete implemented)

### User State Transitions
- **Registered**: When user account is created
- **Activated**: When account becomes active (default)
- **Deactivated**: When is_active changes to false
- **Role Changed**: When user's role is updated (admin only)

## Constraints

### Referential Integrity
- Tasks.owner_id must reference a valid users.id
- No orphaned tasks allowed
- Cascade delete not allowed for user (tasks must be handled separately)

### Business Rules
- Users can only access their own tasks
- Admins can view all tasks but cannot modify/delete
- Email addresses must be unique across all users
- Passwords must be hashed before storage
- Access tokens must be validated for all protected endpoints