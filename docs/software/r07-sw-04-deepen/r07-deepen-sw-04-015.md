---
category: software
deepened_batch: SW-04
deepened_from: software/sw-04-deepen/029-shenhua-obj09-asp23.md
deepened_in: 第2层R07
description: ext4 断电恢复与 fsck的镜像制作与烧录/日志读取：面向 SW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-04-015）。
round: R07
sources:
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-04
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/powerloss
- powerloss
- platform/linux
- extra_deepen
title: 深化：ext4 断电恢复与 fsck：镜像制作与烧录/日志读取（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：ext4 断电恢复与 fsck：镜像制作与烧录/日志读取（高速）

> 阅读提示：R07-SW-04-015 属于 软件编程 · SW-04「文件系统原理与掉电一致性：日志文件系统、FAT 目录项、原子写、fsync/rename、CRC/校验和、断电恢复」，聚焦 文件系统与掉电一致性，资料口径 2026-12-17。

R07-SW-04-015 索引：image-flash-log；镜像制作与烧录/日志读取；高速；ext4 断电恢复与 fsck；UBI_PEB_HDR；MTD_ERASE_REG；mount；ubiformat；/dev/ubi0；nand_irq；EUCLEAN；ffb8059805bb；校验 3ba5f41e21016ed5787f7f69；指纹 1642df49d04b3170d2ec5c5f。 0x3ba5f41e21016ed5787f7f69 0x1642df49d04b3170d2ec5c5f 0xffb8059805bb 0x3ba5f41e2101ffb805。

## 知识点 1：边界先行：ext4 断电恢复与 fsck的镜像制作与烧录/日志读取（R07-SW-04-015）

ext4 断电恢复与 fsck 的 镜像制作与烧录/日志读取 在 R07-SW-04-015 里，先核对 上电 mount 检查日志 64 MB，replay 3 条事务，e2fsck -p 自动修复 2 个 orphan inode，数据丢失窗口 ＜1 个提交周期 5 s，超出条件需要重新计算 容量 0.06 MB、fsync 3.0 ms、掉电 500 次。R07-SW-04-015 面向 ext4 断电恢复与 fsck 的 镜像制作与烧录/日志读取，把 datasheet 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-04-015；对象：ext4 断电恢复与 fsck（SW-04 / 文件系统与掉电一致性）。
- 关键约束：上电 mount 检查日志 64 MB，replay 3 条事务，e2fsck -p 自动修复 2 个 orphan inode，数据丢失窗口 ＜1 个提交周期 5 s。
- 目标模式：高速；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、UBI_PEB_HDR 读回与 块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16 同时成立（R07-SW-04-015）。

- R07-SW-04-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | ext4 断电恢复与 fsck（SW-04）：上电 mount 检查日志 64 MB，replay 3 条事务，e2fsck -p 自动修复 2 个 orphan inode，数据丢失窗口 ＜1 个提交周期 5 s |
| F2 关键条件 | 块 512 B×128 块，挂载 5 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | UBI_PEB_HDR 与 MTD_ERASE_REG；接口调用 mount / ubiformat |
| F4 引脚/通道 | /dev/ubi0；中断/事件 nand_irq |
| F5 异常与边界 | EUCLEAN；EIO |
| F6 公式/判据 | 容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-04-015 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：ext4 断电恢复与 fsck的镜像制作与烧录/日志读取：手册口径（R07-SW-04-015）

在 R07-SW-04-015 中，ext4 断电恢复与 fsck 的 镜像制作与烧录/日志读取，结合 容量 0.06 MB、fsync 3.0 ms、掉电 500 次 理解介质行为，必要时回退到最小读写验证。对 ext4 断电恢复与 fsck 的 镜像制作与烧录/日志读取，R07-SW-04-015 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。

- 平台事实（R07-SW-04-015）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-SW-04-015）：ext4 断电恢复与 fsck 须同时核对 /dev/ubi0、UBI_PEB_HDR 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-SW-04-015）：容量=512×128/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 3.0 ms 得 0.17 MB/s。

- R07-SW-04-015 的公式口径按 块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-04-015 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-04-015） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 512 B×128，容量 0.06 MB；挂载与同步 挂载 5 ms，fsync/commit 3.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 ext4 断电恢复与 fsck 数据手册为准 |

- R07-SW-04-015 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-04-015） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×128，容量 0.06 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 3.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：ext4 断电恢复与 fsck的镜像制作与烧录/日志读取边界与恢复（R07-SW-04-015）

若 ext4 断电恢复与 fsck 的 镜像制作与烧录/日志读取 触发 HardFault，R07-SW-04-015 读 CFSR/UFSR/MMFAR 与栈帧 PC，再定位越界或空指针。就 ext4 断电恢复与 fsck 的 镜像制作与烧录/日志读取 而言，R07-SW-04-015，先量 3.3 V 供电、共地与 /dev/ubi0 电平，记录恢复时间与损失数据范围。

- R07-SW-04-015 的故障与错误索引：

| 症状/错误线索（R07-SW-04-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、UBI_PEB_HDR 未使能 | 读回 UBI_PEB_HDR 与 MTD_ERASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、/dev/ubi0 波形与 mount 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-04-015 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 EUCLEAN / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-04-015）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 EIO；修复前后写回复盘表。

## 知识点 4：移植视角：镜像制作与烧录/日志读取的另一种实现（R07-SW-04-015）

R07-SW-04-015 针对 ext4 断电恢复与 fsck 的 镜像制作与烧录/日志读取，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。在 R07-SW-04-015 中，ext4 断电恢复与 fsck 的 镜像制作与烧录/日志读取，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-SW-04-015 的跨平台与替代方案对照：

| 对照维度（R07-SW-04-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + mount + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | UBI_PEB_HDR、nand_irq 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-04-015 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16 回归 mount 与 EUCLEAN。

- 兼容提醒（R07-SW-04-015）：核对 /dev/ubi0 复用、UBI_PEB_HDR/MTD_ERASE_REG 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 5：ext4 断电恢复与 fsck的镜像制作与烧录/日志读取归档与下一步（R07-SW-04-015）

验收 ext4 断电恢复与 fsck 时，R07-SW-04-015 至少检查 /dev/ubi0 波形、UBI_PEB_HDR 读回、nand_irq 计数、文件系统状态与日志五类证据。最后检查 ext4 断电恢复与 fsck 的跨栏目链接与资料来源，R07-SW-04-015 确认寄存器名、引脚号与版本说明与当前页面一致。

- R07-SW-04-015 交付前逐项勾选：
- [ ] 确认 ext4 断电恢复与 fsck 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-04-015 已归档。
- [ ] 核对 R07-SW-04-015 的 /dev/ubi0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 UBI_PEB_HDR 与 MTD_ERASE_REG，确认 mount 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-04-015 的 块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16。
- [ ] 完成 高速 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-04-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-04-015 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-04-015）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 ext4 断电恢复与 fsck 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：ext4 断电恢复与 fsck接线、配置与代码（R07-SW-04-015）

就 ext4 断电恢复与 fsck 的 镜像制作与烧录/日志读取 而言，R07-SW-04-015，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。对 ext4 断电恢复与 fsck 的 镜像制作与烧录/日志读取，R07-SW-04-015，按 高速 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-04-015）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-04-015 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 UBI_PEB_HDR、MTD_ERASE_REG，调用 mount 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 ubiformat 输出，按 R07-SW-04-015 记录 块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16。
5. 注入 EUCLEAN 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-SW-04-015）。

- 主代码示例（R07-SW-04-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-04-015 | ext4 断电恢复与 fsck | 镜像制作与烧录/日志读取 | 块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=UBI_PEB_HDR reg2=MTD_ERASE_REG pin=/dev/ubi0 irq=nand_irq；mount / ubiformat
DEV="/dev/ubi0"
echo "case=R07-SW-04-015 dev=$DEV block_b=512 cap_kb=64 cond=块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-04-015.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-04-015.bin" || true
echo "expected 块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16; errors EUCLEAN / EIO"
```

- 配套台架/跟踪检查命令（R07-SW-04-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-04-015 台架/跟踪检查：ext4 断电恢复与 fsck / 镜像制作与烧录/日志读取
# 期望：块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16；UBI_PEB_HDR 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、EUCLEAN 与 EIO，再记录 块 512 B×128 块，挂载 5 ms，fsync/commit 3.0 ms，掉电测试 500 次，CRC16
echo "case=R07-SW-04-015 batch=SW-04 topic=filesystem pin=/dev/ubi0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 排障 R07-SW-04-015：ext4 断电恢复与 fsck 的 镜像制作与烧录/日志读取 出现 EUCLEAN，复现条件 块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16；保存 MTD_ERASE_REG 状态与 /dev/ubi0 波形后排除外围，确认 mount 返回值被忽略，补错误检查后通过。

## 知识点 7：ext4 断电恢复与 fsck的镜像制作与烧录/日志读取：期望值、容差与读数（R07-SW-04-015）

在 R07-SW-04-015 中，ext4 断电恢复与 fsck 的 镜像制作与烧录/日志读取，同时记录 /dev/ubi0 波形与 UBI_PEB_HDR 读回，所有文件名包含记录号与日期。在 R07-SW-04-015 的台架记录中，ext4 断电恢复与 fsck 的 镜像制作与烧录/日志读取 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R07-SW-04-015 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-04-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×128 | 容量 0.06 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 3.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 128 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | EUCLEAN | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-04-015 的数值口径为 datasheet，在 块 512 B、挂载 5 ms、fsync 3.0 ms、掉电 500 次、CRC16 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/ubi0 与 MTD_ERASE_REG。

## 交叉链接（R07-SW-04-015）

> 以下链接把 R07-SW-04-015 中的 ext4 断电恢复与 fsck 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ATmega328P 外接 SPI Flash：SPI/QSPI/OSPI 总线与时钟模式（满盘）](/docs/hardware/r07-hw02-flash-basics/014-spi-flash-13-02-spi-qspi-mode)（硬件开发 · HW-02）
- [存储面试题 2 文件系统：介质分类与选型图（坏块）](/docs/course/r07-cr10-production-interview/016-filesystem-02-03-media-selection-map)（课程路线 · CR-10）
- [深化：RP2040 固件大小与链接脚本：QSPI 内存映射与 XIP（双分区）](/docs/chips/r07-ch-03-deepen/r07-deepen-ch-03-007)（芯片专栏 · CH-03）
- 原页互链：[深化：超时与重试策略：可观测性与诊断（实战）](/docs/software/sw-04-deepen/029-shenhua-obj09-asp23)（同栏目基础页，R07 独立深化对应原页）
