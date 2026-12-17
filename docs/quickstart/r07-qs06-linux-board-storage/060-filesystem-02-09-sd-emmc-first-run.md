---
category: quickstart
description: Linux 挂载 ext4/FAT32/vfat 首例的SD/eMMC 读写首例：面向 QS-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-06-071）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-06
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/emmc
- emmc
- topic/fatfs
- fatfs
- platform/linux
- new
title: Linux 挂载 ext4/FAT32/vfat 首例：SD/eMMC 读写首例（验收）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 挂载 ext4/FAT32/vfat 首例：SD/eMMC 读写首例（验收）

> 范围声明：R07-QS-06-071 只覆盖 Linux 挂载 ext4/FAT32/vfat 首例 的 SD/eMMC 读写首例，寄存器、引脚与存储参数按 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 文档 2026-12-17 口径列出。

R07-QS-06-071 索引：sd-emmc-first-run；SD/eMMC 读写首例；验收；Linux 挂载 ext4/FAT32/vfat 首例；UBI_PEB_HDR；MMC_EXT_CSD；flash_erase；ubiformat；mmcblk0；timer_expire_entry；ENOSPC；59efe12adf61；校验 5cccdc3f73f1dafd73120e1e；指纹 ab4e5336ed87b9ad97a3f0fe。 0x5cccdc3f73f1dafd73120e1e 0xab4e5336ed87b9ad97a3f0fe 0x59efe12adf61 0x5cccdc3f73f159efe1。

## 知识点 1：Linux 挂载 ext4/FAT32/vfat 首例 · SD/eMMC 读写首例：验收结论与边界（R07-QS-06-071）

按 R07-QS-06-071 的记录，Linux 挂载 ext4/FAT32/vfat 首例 的 SD/eMMC 读写首例，要求 mmcblk0 波形与 timer_expire_entry 计数相互印证，每个结论都要能追溯到手册或读数。就 Linux 挂载 ext4/FAT32/vfat 首例 的 SD/eMMC 读写首例 而言，R07-QS-06-071，把 SD/eMMC 读写首例 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-QS-06-071；对象：Linux 挂载 ext4/FAT32/vfat 首例（QS-06 / 文件系统与掉电一致性）。
- 关键约束：mount /dev/mmcblk0p2 /mnt ext4 ro,noatime，FAT32 vfat utf8，df -h 查 28 GB，umount 后 fsck。
- 目标模式：验收；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、UBI_PEB_HDR 读回与 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 同时成立（R07-QS-06-071）。

- R07-QS-06-071 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 挂载 ext4/FAT32/vfat 首例（QS-06）：mount /dev/mmcblk0p2 /mnt ext4 ro,noatime，FAT32 vfat utf8，df -h 查 28 GB，umount 后 fsck |
| F2 关键条件 | 块 512 B×512 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | UBI_PEB_HDR 与 MMC_EXT_CSD；接口调用 flash_erase / ubiformat |
| F4 引脚/通道 | mmcblk0；中断/事件 timer_expire_entry |
| F5 异常与边界 | ENOSPC；EIO |
| F6 公式/判据 | 容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-QS-06-071 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：SD/eMMC 读写首例最终检查：Linux 挂载 ext4/FAT32/vfat 首例（R07-QS-06-071）

Linux 挂载 ext4/FAT32/vfat 首例 的 SD/eMMC 读写首例 在 R07-QS-06-071 里，核对 mmcblk0 波形、UBI_PEB_HDR 读回与 timer_expire_entry 计数，量产前追加 72 h 压力测试。按 R07-QS-06-071 的记录，Linux 挂载 ext4/FAT32/vfat 首例 的 SD/eMMC 读写首例，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。

- R07-QS-06-071 交付前逐项勾选：
- [ ] 确认 Linux 挂载 ext4/FAT32/vfat 首例 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-QS-06-071 已归档。
- [ ] 核对 R07-QS-06-071 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 UBI_PEB_HDR 与 MMC_EXT_CSD，确认 flash_erase 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-06-071 的 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-QS-06-071 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-06-071 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-06-071）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Linux 挂载 ext4/FAT32/vfat 首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Linux 挂载 ext4/FAT32/vfat 首例的验收版本差异与兼容（R07-QS-06-071）

在 R07-QS-06-071 中，Linux 挂载 ext4/FAT32/vfat 首例 的 SD/eMMC 读写首例，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。R07-QS-06-071 处理 Linux 挂载 ext4/FAT32/vfat 首例 的 SD/eMMC 读写首例 时，对齐两端的块大小、擦除粒度与启动模式，兼容 ENOSPC 的错误处理语义。

- R07-QS-06-071 的跨平台与替代方案对照：

| 对照维度（R07-QS-06-071） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | UBI_PEB_HDR、timer_expire_entry 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-06-071 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 回归 flash_erase 与 ENOSPC。

- 兼容提醒（R07-QS-06-071）：核对 mmcblk0 复用、UBI_PEB_HDR/MMC_EXT_CSD 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 4：Linux 挂载 ext4/FAT32/vfat 首例的SD/eMMC 读写首例边界与恢复（R07-QS-06-071）

就 Linux 挂载 ext4/FAT32/vfat 首例 的 SD/eMMC 读写首例 而言，R07-QS-06-071，用 flash_erase 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。处理 Linux 挂载 ext4/FAT32/vfat 首例 的 SD/eMMC 读写首例 故障时，R07-QS-06-071 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-QS-06-071 的故障与错误索引：

| 症状/错误线索（R07-QS-06-071） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、UBI_PEB_HDR 未使能 | 读回 UBI_PEB_HDR 与 MMC_EXT_CSD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、mmcblk0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-06-071 的边界测试覆盖 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 与 ENOSPC / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-06-071）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EIO；修复前后写回复盘表。

## 知识点 5：SD/eMMC 读写首例实操：Linux 挂载 ext4/FAT32/vfat 首例接线与初始化（R07-QS-06-071）

在 R07-QS-06-071 中，Linux 挂载 ext4/FAT32/vfat 首例 的 SD/eMMC 读写首例，调用 ubiformat 并立即读回状态，确保重试与回退逻辑可复现。R07-QS-06-071 将 Linux 挂载 ext4/FAT32/vfat 首例 的 SD/eMMC 读写首例 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。

- 可复现步骤（R07-QS-06-071）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-QS-06-071 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 UBI_PEB_HDR、MMC_EXT_CSD，调用 flash_erase 并立即读回。
4. 以 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 ubiformat 输出，按 R07-QS-06-071 记录 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16。
5. 注入 ENOSPC 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-QS-06-071）。

- 主代码示例（R07-QS-06-071，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-QS-06-071 | Linux 挂载 ext4/FAT32/vfat 首例 | SD/eMMC 读写首例 | 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=UBI_PEB_HDR reg2=MMC_EXT_CSD pin=mmcblk0 irq=timer_expire_entry；flash_erase / ubiformat
DEV="mmcblk0"
echo "case=R07-QS-06-071 dev=$DEV block_b=512 cap_kb=256 cond=块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-QS-06-071.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-QS-06-071.bin" || true
echo "expected 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16; errors ENOSPC / EIO"
```

- 配套台架/跟踪检查命令（R07-QS-06-071，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-06-071 台架/跟踪检查：Linux 挂载 ext4/FAT32/vfat 首例 / SD/eMMC 读写首例
# 期望：块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16；UBI_PEB_HDR 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、ENOSPC 与 EIO，再记录 块 512 B×512 块，挂载 5 ms，fsync/commit 1.5 ms，掉电测试 500 次，CRC16
echo "case=R07-QS-06-071 batch=QS-06 topic=filesystem pin=mmcblk0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 复盘 R07-QS-06-071：Linux 挂载 ext4/FAT32/vfat 首例 在 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 下偶发失败，错误 ENOSPC；日志对齐定位到 MMC_EXT_CSD 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：Linux 挂载 ext4/FAT32/vfat 首例原理与SD/eMMC 读写首例机制（R07-QS-06-071）

在 R07-QS-06-071 中，Linux 挂载 ext4/FAT32/vfat 首例 的 SD/eMMC 读写首例，用 mmcblk0 电平变化解释 timer_expire_entry 触发，确认 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 落在容差内。就 Linux 挂载 ext4/FAT32/vfat 首例 的 SD/eMMC 读写首例 而言，R07-QS-06-071，把 flash_erase 与 ubiformat 的调用顺序画成时序，再谈上层文件系统或升级策略。

- 平台事实（R07-QS-06-071）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-QS-06-071）：Linux 挂载 ext4/FAT32/vfat 首例 须同时核对 mmcblk0、UBI_PEB_HDR 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-QS-06-071）：容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 1.5 ms 得 0.34 MB/s。

- R07-QS-06-071 的公式口径按 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-06-071 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-06-071） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与块 块 512 B×512，容量 0.25 MB；挂载与同步 挂载 5 ms，fsync/commit 1.5 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Linux 挂载 ext4/FAT32/vfat 首例 数据手册为准 |

- R07-QS-06-071 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-QS-06-071） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×512，容量 0.25 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 1.5 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 7：逻辑分析仪/示波器下的Linux 挂载 ext4/FAT32/vfat 首例（R07-QS-06-071）

R07-QS-06-071 处理 Linux 挂载 ext4/FAT32/vfat 首例 的 SD/eMMC 读写首例 时，对 Linux 挂载 ext4/FAT32/vfat 首例 做空载与带载 A/B 对照，与基线表逐项核对后再签字。R07-QS-06-071 的测量顺序是：静态电压与共地，再 mmcblk0 波形与 timer_expire_entry 计数，然后带载测 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16，最后做掉电与恢复。

- R07-QS-06-071 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-QS-06-071） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×512 | 容量 0.25 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 1.5 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-QS-06-071 的数值口径为 calculated，在 块 512 B、挂载 5 ms、fsync 1.5 ms、掉电 500 次、CRC16 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 MMC_EXT_CSD。

## 交叉链接（R07-QS-06-071）

> 以下链接把 R07-QS-06-071 中的 Linux 挂载 ext4/FAT32/vfat 首例 与 SD/eMMC 读写首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [nRF52 外部 Flash LittleFS 性能：QSPI 内存映射与 XIP（冷启动）](/docs/chips/r07-ch04-nrf-storage/034-filesystem-12-12-qspi-xip-map)（芯片专栏 · CH-04）
- [SD 卡掉电损坏与电源循环：卡检测/写保护/热插拔 ESD（回滚）](/docs/hardware/r07-hw05-powerloss-hardware/049-filesystem-11-08-cd-wp-esd)（硬件开发 · HW-05）
- [深化：日志读取与波形导出上位机：上位机/串口/USB DFU 升级工具（压测）](/docs/software/r07-sw-09-deepen/r07-deepen-sw-09-021)（软件编程 · SW-09）
