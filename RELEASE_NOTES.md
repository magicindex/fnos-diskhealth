# RAID 阵列健康 v1.10.75

## 本次修复

- **MegaRAID 后 SATA 盘 SMART 命令类型修正**
  - SATA / ATA 盘改用 `-d sat+megaraid,DID`
  - SAS 盘继续使用 `-d megaraid,DID`
  - 修复 WUH721816ALE6L4 等 SATA 盘出现 `Smartctl open device: /dev/bus/0 [megaraid_disk_48] failed: INQUIRY failed`
- **`/dev/bus` 节点自动探测**
  - 优先控制器序号对应节点
  - 失败后自动尝试 `/dev/bus/0`–`/dev/bus/7`
  - SATA 盘必须拿到 ATA SMART 属性表才判定成功，避免误把 SCSI 错误计数器当成成功
- 磁盘详情页原始 SMART 使用相同的有效节点和 `sat+megaraid` / `megaraid` 类型

## 相关修复保留

- 无硬件 RAID 卡时不再弹出采集警告
- 控制器卡片显示卡类型 / 卡系列
- LSI 9364-8i 支持 `perccli64` / `storcli64` 自动回退
- 完全未检测到控制器时不再列出网卡等具体 PCI 设备
- 告警横幅再次点击可取消筛选

## 安全与平台审核修复

- Web 进程以 `diskhealth` 用户运行，非 root
- 生命周期脚本仅负责目录、Socket 和受限 helper 准备
- 历史数据库目录仅允许 `/vol1`–`/vol12`
- 明确拒绝 `/etc`、`/tmp`、`/root`、`/usr`、`/var` 等系统路径
- `@appdata` 与 `@appconf` 归属 `diskhealth`

## 安装包

```text
com.cyberzero.diskhealth_1.10.75_amd64.fpk
SHA256：cf226e892703dad9f360f2e670c6bdc21b2bcd2a9dcc28fc8080ed16273a9aa4
```

## 安装与升级

> **升级提示**：如果升级安装失败，请先卸载旧版本，再重新安装即可。卸载前请备份应用数据、安全码和历史记录。

```bash
fnos-cli app install-fpk com.cyberzero.diskhealth_1.10.75_amd64.fpk --volume-id 1 --yes
```

## 许可证

GPL-3.0-or-later
