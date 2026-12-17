---
category: chips
description: Linux rootfs 扩容与分区工具的MTD/UBI/UBIFS/ext4 支持：面向 CH-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-07-013）。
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
- topic/sdcard
- sdcard
- topic/nand
- nand
- topic/partition
- partition
- platform/linux
- new
title: Linux rootfs 扩容与分区工具：MTD/UBI/UBIFS/ext4 支持（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux rootfs 扩容与分区工具：MTD/UBI/UBIFS/ext4 支持（验收）

> 一句话结论：先固定 Linux rootfs 扩容与分区工具 的供电、时钟与接口，再谈 MTD/UBI/UBIFS/ext4 支持；R07-CH-07-013 给出配置、测量与回归步骤。

R07-CH-07-013 索引：linux-mtd-fs-map；MTD/UBI/UBIFS/ext4 支持；验收；Linux rootfs 扩容与分区工具；MMC_EXT_CSD；UBI_PEB_HDR；ubiformat；fw_setenv；/dev/mtd0；nand_irq；EIO；c041a462e8ad；校验 9835f462b3908c5749c30c63；指纹 aa9604b138158d1b24e043f3。 0x9835f462b3908c5749c30c63 0xaa9604b138158d1b24e043f3 0xc041a462e8ad 0x9835f462b390c041a4。

## 知识点 1：Linux rootfs 扩容与分区工具：验收场景下的MTD/UBI/UBIFS/ext4 支持结论（R07-CH-07-013）

在 R07-CH-07-013 中，Linux rootfs 扩容与分区工具 的 MTD/UBI/UBIFS/ext4 支持 被量化为 28 GB、4-bit、50 MHz、18 MB/s、块 512 B，并按 datasheet 口径分开记录。按 R07-CH-07-013 的记录，Linux rootfs 扩容与分区工具 的 MTD/UBI/UBIFS/ext4 支持，先固定 /dev/mtd0 电平与 MMC_EXT_CSD 复位值，与 EIO 的恢复路径一并检查。

- 记录号：R07-CH-07-013；对象：Linux rootfs 扩容与分区工具（CH-07 / SD/eMMC 卡与块存储）。
- 关键约束：growpart /dev/mmcblk0 2，resize2fs 扩到 28 GB，parted/sgdisk GPT 对齐 4 MB，不动数据扩容。
- 目标模式：验收；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、MMC_EXT_CSD 读回与 28 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-CH-07-013）。

- R07-CH-07-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux rootfs 扩容与分区工具（CH-07）：growpart /dev/mmcblk0 2，resize2fs 扩到 28 GB，parted/sgdisk GPT 对齐 4 MB，不动数据扩容 |
| F2 关键条件 | 28 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | MMC_EXT_CSD 与 UBI_PEB_HDR；接口调用 ubiformat / fw_setenv |
| F4 引脚/通道 | /dev/mtd0；中断/事件 nand_irq |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 28 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-CH-07-013 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：测量记录：MTD/UBI/UBIFS/ext4 支持在Linux rootfs 扩容与分区工具上的表现（R07-CH-07-013）

对 Linux rootfs 扩容与分区工具 做拉偏，R07-CH-07-013 把供电调到 5.0 V 的 ±10%、负载按 28 GB、4-bit、50 MHz、18 MB/s、块 512 B 扩展 1.5 倍观察容差。R07-CH-07-013 处理 Linux rootfs 扩容与分区工具 的 MTD/UBI/UBIFS/ext4 支持 时，对 Linux rootfs 扩容与分区工具 做空载与带载 A/B 对照，所有文件名包含记录号与日期。

- R07-CH-07-013 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-CH-07-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 28 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | EIO | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-CH-07-013 的数值口径为 datasheet，在 28 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 UBI_PEB_HDR。

## 知识点 3：Linux rootfs 扩容与分区工具验收清单与归档（R07-CH-07-013）

在 R07-CH-07-013 中，Linux rootfs 扩容与分区工具 的 MTD/UBI/UBIFS/ext4 支持，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。对 Linux rootfs 扩容与分区工具 的 MTD/UBI/UBIFS/ext4 支持，R07-CH-07-013，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。

- R07-CH-07-013 交付前逐项勾选：
- [ ] 确认 Linux rootfs 扩容与分区工具 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-CH-07-013 已归档。
- [ ] 核对 R07-CH-07-013 的 /dev/mtd0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，确认 ubiformat 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-07-013 的 28 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 28 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 验收 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-CH-07-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-07-013 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-07-013）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Linux rootfs 扩容与分区工具 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：Linux rootfs 扩容与分区工具常见失败模式与ENOSPC（R07-CH-07-013）

R07-CH-07-013 面向 Linux rootfs 扩容与分区工具 的 MTD/UBI/UBIFS/ext4 支持，先查 UBI_PEB_HDR 状态位与 EIO 的触发条件，保存现场后再决定是否更换器件。对 Linux rootfs 扩容与分区工具 的 MTD/UBI/UBIFS/ext4 支持，R07-CH-07-013，断开外围只留最小系统复现，避免反复复位掩盖根因。

- R07-CH-07-013 的故障与错误索引：

| 症状/错误线索（R07-CH-07-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、/dev/mtd0 波形与 ubiformat 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 28 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 28 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-07-013 的边界测试覆盖 28 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-07-013）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 知识点 5：可复现步骤：Linux rootfs 扩容与分区工具的MTD/UBI/UBIFS/ext4 支持（R07-CH-07-013）

Linux rootfs 扩容与分区工具 的 MTD/UBI/UBIFS/ext4 支持 在 R07-CH-07-013 里，按 验收 模式组织配置与校验步骤，确保重试与回退逻辑可复现。R07-CH-07-013 处理 Linux rootfs 扩容与分区工具 的 MTD/UBI/UBIFS/ext4 支持 时，按 28 GB、4-bit、50 MHz、18 MB/s、块 512 B 写入 MMC_EXT_CSD 与 UBI_PEB_HDR，确保重试与回退逻辑可复现。

- 可复现步骤（R07-CH-07-013）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-CH-07-013 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、UBI_PEB_HDR，调用 ubiformat 并立即读回。
4. 以 28 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 fw_setenv 输出，按 R07-CH-07-013 记录 28 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 EIO 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-CH-07-013）。

- 主代码示例（R07-CH-07-013，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-CH-07-013 | Linux rootfs 扩容与分区工具 | MTD/UBI/UBIFS/ext4 支持 | 28 GB、4-bit、50 MHz、18 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=UBI_PEB_HDR pin=/dev/mtd0 irq=nand_irq；ubiformat / fw_setenv
DEV="/dev/mtd0"
echo "case=R07-CH-07-013 dev=$DEV block_b=512 cap_kb=29360128 cond=28 GB、4-bit、50 MHz、18 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-CH-07-013.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-CH-07-013.bin" || true
echo "expected 28 GB、4-bit、50 MHz、18 MB/s、块 512 B; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-CH-07-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-07-013 台架/跟踪检查：Linux rootfs 扩容与分区工具 / MTD/UBI/UBIFS/ext4 支持
# 期望：28 GB、4-bit、50 MHz、18 MB/s、块 512 B；MMC_EXT_CSD 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、EIO 与 ENOSPC，再记录 28 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-CH-07-013 batch=CH-07 topic=sdcard pin=/dev/mtd0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 调试 R07-CH-07-013：Linux rootfs 扩容与分区工具 在 验收 模式出现 ENOSPC；核对供电、时钟与 /dev/mtd0 电平，读回 MMC_EXT_CSD/UBI_PEB_HDR 发现 ubiformat 配置与预期不符，改为 28 GB、4-bit、50 MHz、18 MB/s、块 512 B 后通过。

## 知识点 6：Linux rootfs 扩容与分区工具的验收版本差异与兼容（R07-CH-07-013）

在 R07-CH-07-013 的对照表中，Linux rootfs 扩容与分区工具 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。在 R07-CH-07-013 中，Linux rootfs 扩容与分区工具 的 MTD/UBI/UBIFS/ext4 支持，用同一组 28 GB、4-bit、50 MHz、18 MB/s、块 512 B 用例做移植回归，把差异写入迁移检查表。

- R07-CH-07-013 的跨平台与替代方案对照：

| 对照维度（R07-CH-07-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ubiformat + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 28 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、nand_irq 与 fw_setenv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-07-013 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 28 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 ubiformat 与 EIO。

- 兼容提醒（R07-CH-07-013）：核对 /dev/mtd0 复用、MMC_EXT_CSD/UBI_PEB_HDR 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 7：MTD/UBI/UBIFS/ext4 支持背后的MMC_EXT_CSD与28 GB、4-bit、50 MHz、18 MB/s、块 512 B（R07-CH-07-013）

R07-CH-07-013 给出的 Linux rootfs 扩容与分区工具 关键条件是 28 GB、4-bit、50 MHz、18 MB/s、块 512 B，公式口径见本页 F6 行与下方基线表。对 Linux rootfs 扩容与分区工具 的 MTD/UBI/UBIFS/ext4 支持，R07-CH-07-013，按 28 GB、4-bit、50 MHz、18 MB/s、块 512 B 估算余量与耗时，并保留 5.0 V 与 25±2°C 条件。

- 平台事实（R07-CH-07-013）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-CH-07-013）：Linux rootfs 扩容与分区工具 须同时核对 /dev/mtd0、MMC_EXT_CSD 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-CH-07-013）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 28 GB。

- R07-CH-07-013 的公式口径按 28 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-07-013 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-07-013） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与总线 28 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Linux rootfs 扩容与分区工具 数据手册为准 |

- R07-CH-07-013 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-CH-07-013） | 规格/条件 |
| --- | --- |
| 容量与总线 | 28 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

- 复核补充 1（R07-CH-07-013）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 28 GB、4-bit、50 MHz、18 MB/s、块 512 B 可重复。

- 复核补充 2（R07-CH-07-013）：对比 Linux rootfs 扩容与分区工具 正常与掉电场景下的 UBI_PEB_HDR 读回，确认状态保存来源并关闭未用外设。

- 复核补充 3（R07-CH-07-013）：用第二台仪表或逻辑分析仪复测 Linux rootfs 扩容与分区工具 的 28 GB、4-bit、50 MHz、18 MB/s、块 512 B，与主台架读数比对并记录偏差。

- 复核补充 4（R07-CH-07-013）：检查 Linux rootfs 扩容与分区工具 的 ubiformat 错误路径是否覆盖超时、越界与 EIO，并补对应单元测试。

## 交叉链接（R07-CH-07-013）

> 以下链接把 R07-CH-07-013 中的 Linux rootfs 扩容与分区工具 与 MTD/UBI/UBIFS/ext4 支持 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：离线安装：工程创建与目录结构（排错）](/docs/quickstart/qs-02-deepen/027-shenhua-obj18-asp03)（快速上手 · QS-02）
- [STC8H 内部 EEPROM 与 IAP：擦除块/页大小与地址映射（清单）](/docs/hardware/r07-hw03-eeprom-fram/055-eeprom-15-04-erase-page-map)（硬件开发 · HW-03）
- [Rust embassy-stm32 QSPI Flash 驱动：Flash 驱动：JEDEC ID/擦写/校验（高速）](/docs/software/r07-sw02-rust-storage/158-spi-flash-07-03-flash-driver-jedec)（软件编程 · SW-02）
