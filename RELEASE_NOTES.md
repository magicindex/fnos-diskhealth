# RAID 阵列健康 v1.10.73

## 审核问题修复

- **Web 进程不再以 root 运行**
  - 生命周期脚本以 root 完成目录和 sudoers 准备
  - `cmd/main` 由 root 启动器创建 Socket 后通过 `setuid/setgid` 降权到 `diskhealth`，再启动 Python Web/采集进程
  - 已实测进程 UID 为 `diskhealth`（825），不是 root
  - 硬件访问改为受限特权助手 `bin/privhelper`，仅通过 sudo 执行 perccli / storcli / smartctl / zpool / /dev/bus 准备
- **文件接口路径限制**
  - 自定义历史数据库目录仅允许 `/vol1`–`/vol12` 存储池
  - 明确拒绝 `/etc`、`/tmp`、`/root`、`/usr`、`/var` 等系统路径
  - 使用 `realpath` 校验，阻止 `../` 和符号链接逃逸
  - 创建目录后再次校验，避免创建过程中被替换
- 修复网关访问：应用根目录创建真实 `app.sock`，通过继承 FD 交给非 root 服务进程
- 商店版网关路径与飞牛生成的 fnDomain 对齐：`/app/com-cyberzero-diskhealth-main`
- 实际访问地址：`/app/com-cyberzero-diskhealth-main`
- 干净安装后 `@appdata/.../data` 与 `@appconf/...` 归属 `diskhealth`，非 root Web 进程可保存设置
- **LSI 9364-8i / storcli**：新增 storcli64 自动回退
- **`/dev/bus` 自动探测**：`/dev/bus/N` 开启失败时自动尝试其他 ioctl 节点，修复 `INQUIRY failed` 导致只显示 SCSI 错误计数器的问题
- **无 RAID 卡告警静默**：完全没有硬件 RAID 卡时不再弹出采集警告；仅当 PCI 发现 RAID 控制器但读取失败时提示
- **告警筛选可取消**：点击顶部告警横幅筛选后，再次点击同一横幅可恢复“全部状态”，也可使用“清空筛选”
- **控制器信息展示**：控制器卡片增加卡类型、卡系列标签（如 MegaRAID / 9364-8i）
- **诊断提示优化**：未检测到 RAID 时不再列出网卡等具体 PCI 设备，仅汇总 RAID 控制器类型/系列
- 继续使用飞牛开发者证书签名，包名 `com.cyberzero.diskhealth`

## 安装包

```text
com.cyberzero.diskhealth_1.10.73_amd64.fpk
SHA256：07d108334c6f6035fbe829c63698c6d2c9ada51b40626dd925f33212e8dc9de8
```

## 安装与升级

> **升级提示**：如果升级安装失败，请先卸载旧版本，再重新安装即可。卸载前请备份应用数据、安全码和历史记录。


```bash
fnos-cli app install-fpk com.cyberzero.diskhealth_1.10.73_amd64.fpk --volume-id 1 --yes
```

- 商店版包名为 `com.cyberzero.diskhealth`
- 与旧的本机 `diskhealth` 包属于不同应用身份，不会覆盖旧包
- 应用数据位于新包名对应目录

## 许可证

GPL-3.0-or-later
