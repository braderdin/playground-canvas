# ansible — playbook yaml inventory modules tasks handlers templates

- Category: Linux_Git_Vercel_CICD
- Library ID: /ansible/ansible-documentation
- Source: Context7 MCP

### Running a handler on change in verify-apache.yml

Source: https://github.com/ansible/ansible-documentation/blob/devel/docs/docsite/rst/playbook_guide/playbooks_handlers.rst

Defines a handler that restarts Apache only when the template task reports a change. Handlers execute once after all tasks in the play complete.

```yaml
---
- name: Verify apache installation
  hosts: webservers
  vars:
    http_port: 80
    max_clients: 200
  remote_user: root
  tasks:
    - name: Ensure apache is at the latest version
      ansible.builtin.yum:
        name: httpd
        state: latest

    - name: Write the apache config file
      ansible.builtin.template:
        src: /srv/httpd.j2
        dest: /etc/httpd.conf
      notify:
        - Restart apache

    - name: Ensure apache is running
      ansible.builtin.service:
        name: httpd
        state: started

  handlers:
    - name: Restart apache
      ansible.builtin.service:
        name: httpd
        state: restarted
```

--------------------------------

### Deploy a Jinja2 template using the ansible.builtin.template module

Source: https://github.com/ansible/ansible-documentation/blob/devel/docs/docsite/rst/playbook_guide/playbooks_templating.rst

Writes the server hostname to /tmp/hostname using a Jinja2 template. Files and data used by the template module must be UTF-8 encoded. Templating is evaluated on the Ansible control node before tasks run on target hosts.

```console
├── hostname.yml
├── templates
    └── test.j2
```

```yaml
---
- name: Write hostname
  hosts: all
  tasks:
  - name: write hostname using jinja2
    ansible.builtin.template:
       src: templates/test.j2
       dest: /tmp/hostname
```

```yaml
My name is {{ ansible_facts['hostname'] }}
```

--------------------------------

### Notifying multiple handlers from a single task

Source: https://github.com/ansible/ansible-documentation/blob/devel/docs/docsite/rst/playbook_guide/playbooks_handlers.rst

Notifies multiple handlers by passing a list to the notify keyword. Handlers execute in the order they are defined in the handlers section rather than the order listed in the notify directive.

```yaml
tasks:
- name: Template configuration file
  ansible.builtin.template:
    src: template.j2
    dest: /etc/foo.conf
  notify:
    - Restart apache
    - Restart memcached

handlers:
  - name: Restart memcached
    ansible.builtin.service:
      name: memcached
      state: restarted

  - name: Restart apache
    ansible.builtin.service:
      name: apache
      state: restarted
```

--------------------------------

### Role directory structure with standard subdirectories

Source: https://github.com/ansible/ansible-documentation/blob/devel/docs/docsite/rst/playbook_guide/playbooks_reuse_roles.rst

Illustrates the seven main standard directories of an Ansible role (tasks, handlers, templates, files, vars, defaults, meta) and optional directories for custom modules and plugins. Each role must include at least one of these directories.

```text
roles/
    common/               # this hierarchy represents a "role"
        tasks/            #
            main.yml      #  <-- tasks file can include smaller files if warranted
        handlers/         #
            main.yml      #  <-- handlers file
        templates/        #  <-- files for use with the template resource
            ntp.conf.j2   #  <------- templates end in .j2
        files/            #
            bar.txt       #  <-- files for use with the copy resource
            foo.sh        #  <-- script files for use with the script resource
        vars/             #
            main.yml      #  <-- variables associated with this role
        defaults/         #
            main.yml      #  <-- default lower priority variables for this role
        meta/             #
            main.yml      #  <-- role dependencies
        library/          # roles can also include custom modules
        module_utils/     # roles can also include custom module_utils
        lookup_plugins/   # or other types of plugins, like lookup in this case

    webtier/              # same kind of structure as "common" was above, done for the webtier role
    monitoring/           # ""
    fooapp/               # ""
```

--------------------------------

### Define restart ntpd handler in roles/common/handlers/main.yml

Source: https://github.com/ansible/ansible-documentation/blob/devel/docs/docsite/rst/tips_tricks/sample_setup.rst

Sample handlers file; handlers are only triggered when tasks report changes and run at the end of each play.

```yaml
---
# file: roles/common/handlers/main.yml
- name: restart ntpd
  ansible.builtin.service:
    name: ntpd
    state: restarted
```
