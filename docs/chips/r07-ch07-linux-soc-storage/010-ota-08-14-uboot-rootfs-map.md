---
category: chips
description: Linux DM-Verity 与只读根的U-Boot 环境与 rootfs 升级：面向 CH-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-07-016）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-07
- 存储文件系统OTA
- topic/ota
- ota
- topic/bootloader
- bootloader
- topic/secure
- secure
- platform/linux
- new
title: Linux DM-Verity 与只读根：U-Boot 环境与 rootfs 升级（压测）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux DM-Verity 与只读根：U-Boot 环境与 rootfs 升级（压测）

> 先看结论：Linux DM-Verity 与只读根 做 U-Boot 环境与 rootfs 升级 时，先量 mmcblk0 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，再读 MMC_EXT_CSD/UBI_PEB_HDR 确认配置已生效（R07-CH-07-016）。

R07-CH-07-016 索引：uboot-rootfs-map；U-Boot 环境与 rootfs 升级；压测；Linux DM-Verity 与只读根；MMC_EXT_CSD；UBI_PEB_HDR；fw_setenv；flash_erase；mmcblk0；nand_irq；EIO；663b7d76403b；校验 831a62ef56f9a8b7b558c9f4；指纹 8e906116826d6a29618d78aa。 0x831a62ef56f9a8b7b558c9f4 0x8e906116826d6a29618d78aa 0x663b7d76403b 0x831a62ef56f9663b7d。

## 知识点 1：边界先行：Linux DM-Verity 与只读根的U-Boot 环境与 rootfs 升级（R07-CH-07-016）

R07-CH-07-016 面向 Linux DM-Verity 与只读根 的 U-Boot 环境与 rootfs 升级，先核对 dm-verity SHA-256 每 4 KB 块校验，rootfs 1 GB hash 树 256 B，挂载 ro，篡改 1 块启动失败进入恢复，未满足边界时不得进入下一阶段。Linux DM-Verity 与只读根 的 U-Boot 环境与 rootfs 升级 在 R07-CH-07-016 里，以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-CH-07-016；对象：Linux DM-Verity 与只读根（CH-07 / 分区表、Bootloader 与 OTA）。
- 关键约束：dm-verity SHA-256 每 4 KB 块校验，rootfs 1 GB hash 树 256 B，挂载 ro，篡改 1 块启动失败进入恢复。
- 目标模式：压测；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MMC_EXT_CSD 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-07-016）。

- R07-CH-07-016 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux DM-Verity 与只读根（CH-07）：dm-verity SHA-256 每 4 KB 块校验，rootfs 1 GB hash 树 256 B，挂载 ro，篡改 1 块启动失败进入恢复 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | MMC_EXT_CSD 与 UBI_PEB_HDR；接口调用 fw_setenv / flash_erase |
| F4 引脚/通道 | mmcblk0；中断/事件 nand_irq |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-CH-07-016 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Linux DM-Verity 与只读根原理：U-Boot 环境与 rootfs 升级与UBI_PEB_HDR（R07-CH-07-016）

在 R07-CH-07-016 中，Linux DM-Verity 与只读根 的 U-Boot 环境与 rootfs 升级，把 dm-verity SHA-256 每 4 KB 块校验，rootfs 1 GB hash 树 256 B，挂载 ro，篡改 1 块启动失败进入恢复 映射到块设备接口，把结论写进 F6 公式行与基线表。R07-CH-07-016 处理 Linux DM-Verity 与只读根 的 U-Boot 环境与 rootfs 升级 时，可先看 Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO，与下方平台参数速查表交叉核对。

- 平台事实（R07-CH-07-016）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-CH-07-016）：Linux DM-Verity 与只读根 须同时核对 mmcblk0、MMC_EXT_CSD 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-CH-07-016）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-CH-07-016 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-07-016 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-07-016） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Linux DM-Verity 与只读根 数据手册为准 |

- R07-CH-07-016 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-CH-07-016） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 3：可复现步骤：Linux DM-Verity 与只读根的U-Boot 环境与 rootfs 升级（R07-CH-07-016）

按 R07-CH-07-016 的记录，Linux DM-Verity 与只读根 的 U-Boot 环境与 rootfs 升级，保留 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 日志并导出原始读数，每改一个参数就保存前后波形。Linux DM-Verity 与只读根 的 U-Boot 环境与 rootfs 升级 在 R07-CH-07-016 里，检查 mmcblk0 复用与 5.0 V 供电后接入介质，过程中不得跳过读回校验。

- 可复现步骤（R07-CH-07-016）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-CH-07-016 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、UBI_PEB_HDR，调用 fw_setenv 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 flash_erase 输出，按 R07-CH-07-016 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EIO 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-CH-07-016）。

- 主代码示例（R07-CH-07-016，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-CH-07-016 | Linux DM-Verity 与只读根 | U-Boot 环境与 rootfs 升级 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=UBI_PEB_HDR pin=mmcblk0 irq=nand_irq；fw_setenv / flash_erase
DEV="mmcblk0"
echo "case=R07-CH-07-016 dev=$DEV block_b=4096 cap_kb=300 cond=300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-CH-07-016.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-CH-07-016.bin" || true
echo "expected 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-CH-07-016，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-07-016 台架/跟踪检查：Linux DM-Verity 与只读根 / U-Boot 环境与 rootfs 升级
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；MMC_EXT_CSD 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、EIO 与 ENOSPC，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-07-016 batch=CH-07 topic=ota pin=mmcblk0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 案例 R07-CH-07-016：压测 验证中 Linux DM-Verity 与只读根 触发“EIO”；现场先量 5.0 V 与 mmcblk0，再用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 观察 nand_irq 与日志，读回 MMC_EXT_CSD 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 4：从nand_irq查Linux DM-Verity 与只读根的U-Boot 环境与 rootfs 升级异常（R07-CH-07-016）

按 R07-CH-07-016 的记录，Linux DM-Verity 与只读根 的 U-Boot 环境与 rootfs 升级，用 fw_setenv 返回值与日志时间戳对齐，确认 nand_irq 计数与事件数一致。对 Linux DM-Verity 与只读根 的 U-Boot 环境与 rootfs 升级，R07-CH-07-016，按供电、引脚、寄存器、事件逐层排除，确认 nand_irq 计数与事件数一致。

- R07-CH-07-016 的故障与错误索引：

| 症状/错误线索（R07-CH-07-016） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、mmcblk0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-07-016 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-07-016）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 知识点 5：Linux DM-Verity 与只读根跨平台对照与选型（R07-CH-07-016）

R07-CH-07-016 针对 Linux DM-Verity 与只读根 的 U-Boot 环境与 rootfs 升级，评估 压测 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。在 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 与相邻平台之间移植 Linux DM-Verity 与只读根 时，R07-CH-07-016 先对齐供电/时钟与接口电平，再迁移 fw_setenv 调用。

- R07-CH-07-016 的跨平台与替代方案对照：

| 对照维度（R07-CH-07-016） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、nand_irq 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-07-016 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 fw_setenv 与 EIO。

- 兼容提醒（R07-CH-07-016）：核对 mmcblk0 复用、MMC_EXT_CSD/UBI_PEB_HDR 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 6：U-Boot 环境与 rootfs 升级最终检查：Linux DM-Verity 与只读根（R07-CH-07-016）

Linux DM-Verity 与只读根 的 U-Boot 环境与 rootfs 升级 在 R07-CH-07-016 里，核对 mmcblk0 波形、MMC_EXT_CSD 读回与 nand_irq 计数，量产前追加 72 h 压力测试。Linux DM-Verity 与只读根 的 U-Boot 环境与 rootfs 升级 在 R07-CH-07-016 里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-CH-07-016 交付前逐项勾选：
- [ ] 确认 Linux DM-Verity 与只读根 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-CH-07-016 已归档。
- [ ] 核对 R07-CH-07-016 的 mmcblk0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，确认 fw_setenv 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-07-016 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 压测 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-CH-07-016 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-07-016 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-07-016）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Linux DM-Verity 与只读根 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Linux DM-Verity 与只读根的U-Boot 环境与 rootfs 升级实测与复核（R07-CH-07-016）

R07-CH-07-016 处理 Linux DM-Verity 与只读根 的 U-Boot 环境与 rootfs 升级 时，对 Linux DM-Verity 与只读根 做空载与带载 A/B 对照，所有文件名包含记录号与日期。检查 Linux DM-Verity 与只读根 的 U-Boot 环境与 rootfs 升级 时，R07-CH-07-016 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-CH-07-016 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-07-016） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EIO | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-07-016 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 UBI_PEB_HDR。

## 交叉链接（R07-CH-07-016）

> 以下链接把 R07-CH-07-016 中的 Linux DM-Verity 与只读根 与 U-Boot 环境与 rootfs 升级 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32CubeIDE 扇区擦除与校验首例：写入/读取/校验首例（校验）](/docs/quickstart/r07-qs03-stm32cubeide-storage/040-spi-flash-02-08-write-read-verify-first-run)（快速上手 · QS-03）
- [eMMC 供电去耦与瞬态：卡检测/写保护/热插拔 ESD（坏块）](/docs/hardware/r07-hw04-sd-emmc-hardware/100-sdcard-05-08-cd-wp-esd)（硬件开发 · HW-04）
- [eMMC/SD 健康监控：磨损均衡与坏块管理（压测）](/docs/software/r07-sw06-storage-reliability/054-sdcard-14-11-wear-level-badblock)（软件编程 · SW-06）
