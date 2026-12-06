# RAID 阵列健康 v1.10.63

## 审核问题修复

- **Web 进程不再以 root 运行**
  - 生命周期脚本以 root 完成目录和 sudoers 准备
  - `cmd/main` 使用 `setpriv` 降权到 `diskhealth` 用户后启动 Python Web/采集进程
  - 已实测进程 UID 为 `diskhealth`（825），不是 root
  - 硬件访问改为受限特权助手 `bin/privhelper`，仅通过 sudo 执行 perccli / smartctl / zpool / /dev/bus 准备
- **文件接口路径限制**
  - 自定义历史数据库目录仅允许 `/vol1`–`/vol12` 存储池
  - 明确拒绝 `/etc`、`/tmp`、`/root`、`/usr`、`/var` 等系统路径
  - 使用 `realpath` 校验，阻止 `../` 和符号链接逃逸
  - 创建目录后再次校验，避免创建过程中被替换
- 修复网关访问：应用根目录创建真实 `app.sock`，通过继承 FD 交给非 root 服务进程
- 商店版网关路径与飞牛生成的 fnDomain 对齐：`/app/com-cyberzero-diskhealth-main`
- 实际访问地址：`/app/com-cyberzero-diskhealth-main`
- 干净安装后 `@appdata/.../data` 与 `@appconf/...` 归属 `diskhealth`，非 root Web 进程可保存设置
- 继续使用飞牛开发者证书签名，包名 `com.cyberzero.diskhealth`

## 安装包

```text
com.cyberzero.diskhealth_1.10.63_amd64.fpk
SHA256：c84fb5fa5f060fa756b0b3bb6eb97a7ba06245bb6b7d86d785ac5f178a82ed7a
```

## 安装与升级

```bash
fnos-cli app install-fpk com.cyberzero.diskhealth_1.10.63_amd64.fpk --volume-id 1 --yes
```

- 商店版包名为 `com.cyberzero.diskhealth`
- 与旧的本机 `diskhealth` 包属于不同应用身份，不会覆盖旧包
- 应用数据位于新包名对应目录

## 许可证

GPL-3.0-or-later
