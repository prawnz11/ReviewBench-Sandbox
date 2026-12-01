function getActiveUsers(users) {
    return users.filter(function(user) {
        return user.active;
    });
}
