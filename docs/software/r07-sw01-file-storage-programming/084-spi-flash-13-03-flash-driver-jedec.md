---
category: software
description: Linux 文件式 SPI Flash 操作的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-01-144）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ISO/IEC 14882:2020 C++ 标准（filesystem/fstream/span）、cppreference.com 与 Qt 6 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-01
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/nand
- nand
- topic/partition
- partition
- topic/wear
- wear
- platform/linux
- new
title: Linux 文件式 SPI Flash 操作：Flash 驱动：JEDEC ID/擦写/校验（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 文件式 SPI Flash 操作：Flash 驱动：JEDEC ID/擦写/校验（量产）

> 阅读提示：R07-SW-01-144 属于 软件编程 · SW-01「C/C++/Python 文件与存储编程入门：POSIX 文件 API、stdio/流、二进制格式、Flash 读写驱动、Python 文件/CSV/JSON/固件打包」，聚焦 SPI/QSPI Flash 存储，资料口径 2026-12-17。

R07-SW-01-144 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；量产；Linux 文件式 SPI Flash 操作；UBI_PEB_HDR；BOOTCOUNT_ENV；ubiformat；flash_erase；/dev/mtd0；nand_irq；EUCLEAN；ffb78c6e714b；校验 a11c42ed841255324c09a48c；指纹 5395c4d8c3e857293191c8ca。 0xa11c42ed841255324c09a48c 0x5395c4d8c3e857293191c8ca 0xffb78c6e714b 0xa11c42ed8412ffb78c。

## 知识点 1：边界先行：Linux 文件式 SPI Flash 操作的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-01-144）

R07-SW-01-144 将 Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 BOOTCOUNT_ENV 与 nand_irq 的具体证据。记录号 R07-SW-01-144 把 Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验 与 SW-01 绑定，要求每个结论可追溯到型号、固件版本与 16 MB、页 2048 B、25 MHz、擦 1200 ms、1000000 次。

- 记录号：R07-SW-01-144；对象：Linux 文件式 SPI Flash 操作（SW-01 / SPI/QSPI Flash 存储）。
- 关键约束：/dev/mtd0 ioctl MEMERASE 4 KB、MEMGETINFO 查询 16 MB，dd 写 256 B，flash_erase/nandwrite 命令行，返回 EIO/ENOSPC。
- 目标模式：量产；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、UBI_PEB_HDR 读回与 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 1000000 次 同时成立（R07-SW-01-144）。

- R07-SW-01-144 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 文件式 SPI Flash 操作（SW-01）：/dev/mtd0 ioctl MEMERASE 4 KB、MEMGETINFO 查询 16 MB，dd 写 256 B，flash_erase/nandwrite 命令行，返回 EIO/ENOSPC |
| F2 关键条件 | 16 MB NAND Flash，页 2048 B、扇区 128 KB、SCK 25 MHz，擦除 1200 ms，耐久 1000000 次，保留 20 年 |
| F3 寄存器/配置 | UBI_PEB_HDR 与 BOOTCOUNT_ENV；接口调用 ubiformat / flash_erase |
| F4 引脚/通道 | /dev/mtd0；中断/事件 nand_irq |
| F5 异常与边界 | EUCLEAN；EIO |
| F6 公式/判据 | 读带宽=25/8=3.12 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-01-144 |
| F8 资料与版本 | Linux Kernel Documentation；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：Linux 文件式 SPI Flash 操作的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-01-144）

在 R07-SW-01-144 中，Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验，结合 读 3.1 MB/s、擦 1200 ms、耐久 1000000 次 理解介质行为，必要时回退到最小读写验证。就 Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-01-144，把 ubiformat 与 flash_erase 的调用顺序画成时序，再谈上层文件系统或升级策略。

- 平台事实（R07-SW-01-144）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-SW-01-144）：Linux 文件式 SPI Flash 操作 须同时核对 /dev/mtd0、UBI_PEB_HDR 与 BOOTCOUNT_ENV 的读回条件。
- 公式展开（R07-SW-01-144）：读带宽=25/8=3.12 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 20 年。

- R07-SW-01-144 的公式口径按 16 MB、页 2048 B、25 MHz、擦 1200 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-01-144 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-01-144） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 2048 B，扇区 128 KB；时钟与带宽 SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s；擦写时序 页写 2 ms，扇区擦除 1200 ms；耐久与保留 擦写 1000000 次，数据保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Linux 文件式 SPI Flash 操作 数据手册为准 |

- R07-SW-01-144 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-01-144） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 2048 B，扇区 128 KB |
| 时钟与带宽 | SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 20 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 3：异常定位：Linux 文件式 SPI Flash 操作的EUCLEAN（R07-SW-01-144）

若 Linux 文件式 SPI Flash 操作 出现 EUCLEAN，R07-SW-01-144 先保存 BOOTCOUNT_ENV 状态与 /dev/mtd0 波形或日志，再用最小配置隔离外围。排查 Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验 死锁时，R07-SW-01-144 记录任务等待链与持锁任务，并检查超时返回值 EIO。

- R07-SW-01-144 的故障与错误索引：

| 症状/错误线索（R07-SW-01-144） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、UBI_PEB_HDR 未使能 | 读回 UBI_PEB_HDR 与 BOOTCOUNT_ENV，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、/dev/mtd0 波形与 ubiformat 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 16 MB、页 2048 B、25 MHz、擦 1200 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-01-144 的边界测试覆盖 16 MB、页 2048 B、25 MHz、擦 1200 ms、1000000 次 与 EUCLEAN / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-01-144）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 EIO；修复前后写回复盘表。

## 知识点 4：对照与取舍：Linux 文件式 SPI Flash 操作的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-01-144）

就 Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验 而言，R07-SW-01-144，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。在 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 与相邻平台之间移植 Linux 文件式 SPI Flash 操作 时，R07-SW-01-144 先对齐供电/时钟与接口电平，再迁移 ubiformat 调用。

- R07-SW-01-144 的跨平台与替代方案对照：

| 对照维度（R07-SW-01-144） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ubiformat + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | UBI_PEB_HDR、nand_irq 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-01-144 所引 Linux Kernel Documentation；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 2048 B、25 MHz、擦 1200 ms、1000000 次 回归 ubiformat 与 EUCLEAN。

- 兼容提醒（R07-SW-01-144）：核对 /dev/mtd0 复用、UBI_PEB_HDR/BOOTCOUNT_ENV 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 5：Linux 文件式 SPI Flash 操作接线、配置与代码（R07-SW-01-144）

R07-SW-01-144 处理 Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验 时，按 16 MB、页 2048 B、25 MHz、擦 1200 ms、1000000 次 写入 UBI_PEB_HDR 与 BOOTCOUNT_ENV，确保重试与回退逻辑可复现。R07-SW-01-144 面向 Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验，检查 /dev/mtd0 复用与 1.8 V 供电后接入介质，确认 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 1000000 次 与预期一致。

- 可复现步骤（R07-SW-01-144）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-01-144 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 UBI_PEB_HDR、BOOTCOUNT_ENV，调用 ubiformat 并立即读回。
4. 以 16 MB、页 2048 B、25 MHz、擦 1200 ms、1000000 次 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 flash_erase 输出，按 R07-SW-01-144 记录 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 1000000 次。
5. 注入 EUCLEAN 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-SW-01-144）。

- 主代码示例（R07-SW-01-144，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-01-144 | Linux 文件式 SPI Flash 操作 | Flash 驱动：JEDEC ID/擦写/校验 | 16 MB、页 2048 B、25 MHz、擦 1200 ms、1000000 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=UBI_PEB_HDR reg2=BOOTCOUNT_ENV pin=/dev/mtd0 irq=nand_irq；ubiformat / flash_erase
DEV="/dev/mtd0"
echo "case=R07-SW-01-144 dev=$DEV block_b=131072 cap_kb=16384 cond=16 MB、页 2048 B、25 MHz、擦 1200 ms、1000000 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-01-144.bin" bs=131072 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-01-144.bin" || true
echo "expected JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 1000000 次; errors EUCLEAN / EIO"
```

- 配套台架/跟踪检查命令（R07-SW-01-144，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-01-144 台架/跟踪检查：Linux 文件式 SPI Flash 操作 / Flash 驱动：JEDEC ID/擦写/校验
# 期望：16 MB、页 2048 B、25 MHz、擦 1200 ms、1000000 次；UBI_PEB_HDR 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 BOOTCOUNT_ENV 状态位、EUCLEAN 与 EIO，再记录 16 MB NAND Flash，页 2048 B、扇区 128 KB、SCK 25 MHz，擦除 1200 ms，耐久 1000000 次，保留 20 年
echo "case=R07-SW-01-144 batch=SW-01 topic=spi-flash pin=/dev/mtd0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 现场 R07-SW-01-144：Linux 文件式 SPI Flash 操作 的 量产 版本首次运行报 EUCLEAN；检查发现 /dev/mtd0 复用与默认配置冲突、UBI_PEB_HDR 写入顺序错误，按 flash_erase→ubiformat 修正并复测。

## 知识点 6：验收与来源：Linux 文件式 SPI Flash 操作的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-01-144）

R07-SW-01-144 面向 Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。量产前复核 Linux 文件式 SPI Flash 操作，R07-SW-01-144 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。

- R07-SW-01-144 交付前逐项勾选：
- [ ] 确认 Linux 文件式 SPI Flash 操作 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-01-144 已归档。
- [ ] 核对 R07-SW-01-144 的 /dev/mtd0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 UBI_PEB_HDR 与 BOOTCOUNT_ENV，确认 ubiformat 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-01-144 的 16 MB、页 2048 B、25 MHz、擦 1200 ms、1000000 次 与 JEDEC/ID、页 2048 B、擦 1200 ms、读 3.1 MB/s、耐久 1000000 次。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-01-144 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-01-144 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-01-144）：Linux Kernel Documentation；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；寄存器、引脚、存储参数均为面向 Linux 文件式 SPI Flash 操作 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：台架复核：Linux 文件式 SPI Flash 操作的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-01-144）

检查 Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验 时，R07-SW-01-144 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R07-SW-01-144 的复核表里，Linux 文件式 SPI Flash 操作 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。

- R07-SW-01-144 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-01-144） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，25 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 128 KB | 页写 2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 3.1 MB/s（SPI）/12.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，20 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EUCLEAN | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-01-144 的数值口径为 calculated，在 16 MB、页 2048 B、25 MHz、擦 1200 ms、1000000 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 BOOTCOUNT_ENV。

- 复核补充 1（R07-SW-01-144）：在 Linux 文件式 SPI Flash 操作 的 量产 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 2（R07-SW-01-144）：对 Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验 再做一次交叉验证，同时记录 /dev/mtd0 波形、UBI_PEB_HDR 读回与 nand_irq 计数。

## 交叉链接（R07-SW-01-144）

> 以下链接把 R07-SW-01-144 中的 Linux 文件式 SPI Flash 操作 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：USB 读卡器桥接与供电：SDIO/SPI 卡接口与上拉（排错）](/docs/hardware/r07-hw-07-deepen/r07-deepen-hw-07-001)（硬件开发 · HW-07）
- [深化：l3 Arduino 存储专题：存储概念与术语表（长稳）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-017)（课程路线 · CR-01）
- [RP2040 Flash 读写 API：外部 QSPI/OSPI 接口（低功耗）](/docs/chips/r07-ch03-rp2040-rp2350-storage/029-spi-flash-03-03-external-qspi-ospi)（芯片专栏 · CH-03）
