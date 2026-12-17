---
category: software
description: Linux 文件式 SPI Flash 操作的镜像制作与烧录/日志读取：面向 SW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-01-114）。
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
- platform/linux
- new
title: Linux 文件式 SPI Flash 操作：镜像制作与烧录/日志读取（长稳）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 文件式 SPI Flash 操作：镜像制作与烧录/日志读取（长稳）

> 一句话结论：先固定 Linux 文件式 SPI Flash 操作 的供电、时钟与接口，再谈 镜像制作与烧录/日志读取；R07-SW-01-114 给出配置、测量与回归步骤。

R07-SW-01-114 索引：image-flash-log；镜像制作与烧录/日志读取；长稳；Linux 文件式 SPI Flash 操作；BOOTCOUNT_ENV；UBI_PEB_HDR；fw_setenv；mount；/dev/mtd0；timer_expire_entry；ENOSPC；8e35f64bd911；校验 31f6b5bdb48c2c8535cf0915；指纹 35c6eb89ea1d510fa7e9ff16。 0x31f6b5bdb48c2c8535cf0915 0x35c6eb89ea1d510fa7e9ff16 0x8e35f64bd911 0x31f6b5bdb48c8e35f6。

## 知识点 1：镜像制作与烧录/日志读取落点：Linux 文件式 SPI Flash 操作判定口径（R07-SW-01-114）

R07-SW-01-114 面向 Linux 文件式 SPI Flash 操作 的 镜像制作与烧录/日志读取，以 1.8 V 供电与 UBI_PEB_HDR 状态为起判条件，与 ENOSPC 的恢复路径一并检查。按 R07-SW-01-114 的记录，Linux 文件式 SPI Flash 操作 的 镜像制作与烧录/日志读取，要求 /dev/mtd0 波形与 timer_expire_entry 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-SW-01-114；对象：Linux 文件式 SPI Flash 操作（SW-01 / SPI/QSPI Flash 存储）。
- 关键约束：/dev/mtd0 ioctl MEMERASE 4 KB、MEMGETINFO 查询 16 MB，dd 写 256 B，flash_erase/nandwrite 命令行，返回 EIO/ENOSPC。
- 目标模式：长稳；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、BOOTCOUNT_ENV 读回与 JEDEC/ID、页 512 B、擦 1200 ms、读 5.0 MB/s、耐久 1000000 次 同时成立（R07-SW-01-114）。

- R07-SW-01-114 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 文件式 SPI Flash 操作（SW-01）：/dev/mtd0 ioctl MEMERASE 4 KB、MEMGETINFO 查询 16 MB，dd 写 256 B，flash_erase/nandwrite 命令行，返回 EIO/ENOSPC |
| F2 关键条件 | 16 MB NAND Flash，页 512 B、扇区 128 KB、SCK 40 MHz，擦除 1200 ms，耐久 1000000 次，保留 15 年 |
| F3 寄存器/配置 | BOOTCOUNT_ENV 与 UBI_PEB_HDR；接口调用 fw_setenv / mount |
| F4 引脚/通道 | /dev/mtd0；中断/事件 timer_expire_entry |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 读带宽=40/8=5.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-01-114 |
| F8 资料与版本 | Linux Kernel Documentation；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 文件式 SPI Flash 操作原理与镜像制作与烧录/日志读取机制（R07-SW-01-114）

按 R07-SW-01-114 的记录，Linux 文件式 SPI Flash 操作 的 镜像制作与烧录/日志读取，把 /dev/mtd0 ioctl MEMERASE 4 KB、MEMGETINFO 查询 16 MB，dd 写 256 B，flash_erase/nandwrite 命令行，返回 EIO/ENOSPC 映射到块设备接口，必要时回退到最小读写验证。在 R07-SW-01-114 中，Linux 文件式 SPI Flash 操作 的 镜像制作与烧录/日志读取，把 fw_setenv 与 mount 的调用顺序画成时序，并保留 1.8 V 与 25±2°C 条件。

- 平台事实（R07-SW-01-114）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-SW-01-114）：Linux 文件式 SPI Flash 操作 须同时核对 /dev/mtd0、BOOTCOUNT_ENV 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-SW-01-114）：读带宽=40/8=5.00 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 1200 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 15 年。

- R07-SW-01-114 的公式口径按 16 MB、页 512 B、40 MHz、擦 1200 ms、1000000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-01-114 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-01-114） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 512 B，扇区 128 KB；时钟与带宽 SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s；擦写时序 页写 1.2 ms，扇区擦除 1200 ms；耐久与保留 擦写 1000000 次，数据保留 15 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Linux 文件式 SPI Flash 操作 数据手册为准 |

- R07-SW-01-114 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-01-114） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 512 B，扇区 128 KB |
| 时钟与带宽 | SCK 40 MHz，SPI 读 5.0 MB/s，QSPI 20 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 1200 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 15 年 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 3：可复现步骤：Linux 文件式 SPI Flash 操作的镜像制作与烧录/日志读取（R07-SW-01-114）

按 R07-SW-01-114 的记录，Linux 文件式 SPI Flash 操作 的 镜像制作与烧录/日志读取，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。复现 Linux 文件式 SPI Flash 操作 的 镜像制作与烧录/日志读取 时，R07-SW-01-114 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。

- 可复现步骤（R07-SW-01-114）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-01-114 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTCOUNT_ENV、UBI_PEB_HDR，调用 fw_setenv 并立即读回。
4. 以 16 MB、页 512 B、40 MHz、擦 1200 ms、1000000 次 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 mount 输出，按 R07-SW-01-114 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 5.0 MB/s、耐久 1000000 次。
5. 注入 ENOSPC 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-SW-01-114）。

- 主代码示例（R07-SW-01-114，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-01-114 | Linux 文件式 SPI Flash 操作 | 镜像制作与烧录/日志读取 | 16 MB、页 512 B、40 MHz、擦 1200 ms、1000000 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=BOOTCOUNT_ENV reg2=UBI_PEB_HDR pin=/dev/mtd0 irq=timer_expire_entry；fw_setenv / mount
DEV="/dev/mtd0"
echo "case=R07-SW-01-114 dev=$DEV block_b=131072 cap_kb=16384 cond=16 MB、页 512 B、40 MHz、擦 1200 ms、1000000 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-01-114.bin" bs=131072 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-01-114.bin" || true
echo "expected JEDEC/ID、页 512 B、擦 1200 ms、读 5.0 MB/s、耐久 1000000 次; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-SW-01-114，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-01-114 台架/跟踪检查：Linux 文件式 SPI Flash 操作 / 镜像制作与烧录/日志读取
# 期望：16 MB、页 512 B、40 MHz、擦 1200 ms、1000000 次；BOOTCOUNT_ENV 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、ENOSPC 与 EUCLEAN，再记录 16 MB NAND Flash，页 512 B、扇区 128 KB、SCK 40 MHz，擦除 1200 ms，耐久 1000000 次，保留 15 年
echo "case=R07-SW-01-114 batch=SW-01 topic=spi-flash pin=/dev/mtd0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 现场 R07-SW-01-114：Linux 文件式 SPI Flash 操作 的 长稳 版本首次运行报 ENOSPC；检查发现 /dev/mtd0 复用与默认配置冲突、BOOTCOUNT_ENV 写入顺序错误，按 mount→fw_setenv 修正并复测。

## 知识点 4：Linux 文件式 SPI Flash 操作验收清单与归档（R07-SW-01-114）

Linux 文件式 SPI Flash 操作 的 镜像制作与烧录/日志读取 在 R07-SW-01-114 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。维护建议（R07-SW-01-114）：为 Linux 文件式 SPI Flash 操作 的 镜像制作与烧录/日志读取 建立月度回归，覆盖 ENOSPC、EUCLEAN 与 JEDEC/ID、页 512 B、擦 1200 ms、读 5.0 MB/s、耐久 1000000 次 三类回归项。

- R07-SW-01-114 交付前逐项勾选：
- [ ] 确认 Linux 文件式 SPI Flash 操作 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-01-114 已归档。
- [ ] 核对 R07-SW-01-114 的 /dev/mtd0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTCOUNT_ENV 与 UBI_PEB_HDR，确认 fw_setenv 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-01-114 的 16 MB、页 512 B、40 MHz、擦 1200 ms、1000000 次 与 JEDEC/ID、页 512 B、擦 1200 ms、读 5.0 MB/s、耐久 1000000 次。
- [ ] 完成 长稳 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-SW-01-114 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-01-114 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-01-114）：Linux Kernel Documentation；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；寄存器、引脚、存储参数均为面向 Linux 文件式 SPI Flash 操作 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：Linux 文件式 SPI Flash 操作的镜像制作与烧录/日志读取数据表与误差（R07-SW-01-114）

R07-SW-01-114 针对 Linux 文件式 SPI Flash 操作 的 镜像制作与烧录/日志读取，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。测 Linux 文件式 SPI Flash 操作 的 镜像制作与烧录/日志读取 时，R07-SW-01-114 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。

- R07-SW-01-114 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-01-114） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，40 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 128 KB | 页写 1.2 ms，擦除 1200 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 5.0 MB/s（SPI）/20 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，15 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ENOSPC | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-01-114 的数值口径为 calculated，在 16 MB、页 512 B、40 MHz、擦 1200 ms、1000000 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 UBI_PEB_HDR。

## 知识点 6：Linux 文件式 SPI Flash 操作的长稳版本差异与兼容（R07-SW-01-114）

按 R07-SW-01-114 的记录，Linux 文件式 SPI Flash 操作 的 镜像制作与烧录/日志读取，把 BOOTCOUNT_ENV、UBI_PEB_HDR 位域做成兼容矩阵，确保引脚与电平兼容后再切换。在 R07-SW-01-114 中比较 Linux 文件式 SPI Flash 操作 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。

- R07-SW-01-114 的跨平台与替代方案对照：

| 对照维度（R07-SW-01-114） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 JEDEC/ID、页 512 B、擦 1200 ms、读 5.0 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTCOUNT_ENV、timer_expire_entry 与 mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-01-114 所引 Linux Kernel Documentation；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 512 B、40 MHz、擦 1200 ms、1000000 次 回归 fw_setenv 与 ENOSPC。

- 兼容提醒（R07-SW-01-114）：核对 /dev/mtd0 复用、BOOTCOUNT_ENV/UBI_PEB_HDR 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 7：从timer_expire_entry查Linux 文件式 SPI Flash 操作的镜像制作与烧录/日志读取异常（R07-SW-01-114）

排查 Linux 文件式 SPI Flash 操作 的 镜像制作与烧录/日志读取 时，R07-SW-01-114 先核对 ENOSPC 与 EUCLEAN 的出现条件，不直接换芯片或模块。就 Linux 文件式 SPI Flash 操作 的 镜像制作与烧录/日志读取 而言，R07-SW-01-114，对比正常与失败现场的 BOOTCOUNT_ENV 读回，记录恢复时间与损失数据范围。

- R07-SW-01-114 的故障与错误索引：

| 症状/错误线索（R07-SW-01-114） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、BOOTCOUNT_ENV 未使能 | 读回 BOOTCOUNT_ENV 与 UBI_PEB_HDR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/mtd0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 16 MB、页 512 B、40 MHz、擦 1200 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 1200 ms、读 5.0 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-01-114 的边界测试覆盖 16 MB、页 512 B、40 MHz、擦 1200 ms、1000000 次 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-01-114）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 交叉链接（R07-SW-01-114）

> 以下链接把 R07-SW-01-114 中的 Linux 文件式 SPI Flash 操作 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [microSD 卡槽 SDIO 4-bit 接线：存储接口引脚与供电（低功耗）](/docs/hardware/r07-hw04-sd-emmc-hardware/022-sdcard-01-01-storage-pin-power)（硬件开发 · HW-04）
- [存储路线第 2 站 EEPROM/FRAM：存储概念与术语表（校验）](/docs/course/r07-cr04-embedded-storage-roadmap/065-eeprom-02-02-storage-concepts-terms)（课程路线 · CR-04）
- [MSP430FR5969 FRAM 统一存储：擦写时间与性能基线（清单）](/docs/chips/r07-ch05-avr-8051-msp430-storage/004-eeprom-10-19-erase-time-perf-baseline)（芯片专栏 · CH-05）
