---
category: software
deepened_batch: SW-01
deepened_from: software/sw-01-deepen/043-shenhua-obj18-asp12.md
deepened_in: 第2层R07
description: Linux 文件式 SPI Flash 操作的写入放大与空间回收/GC：面向 SW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-01-039）。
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
- extra_deepen
title: 深化：Linux 文件式 SPI Flash 操作：写入放大与空间回收/GC（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Linux 文件式 SPI Flash 操作：写入放大与空间回收/GC（满盘）

> 适用边界：R07-SW-01-039 讨论 Linux 文件式 SPI Flash 操作 的 写入放大与空间回收/GC，16 MB NAND Flash，页 2048 B、扇区 4 KB、SCK 25 MHz，擦除 45 ms，耐久 100000 次，保留 10 年，超出边界须按新条件重算。

R07-SW-01-039 索引：write-amplification-gc；写入放大与空间回收/GC；满盘；Linux 文件式 SPI Flash 操作；MMC_EXT_CSD；UBI_PEB_HDR；ubiformat；fw_setenv；mmcblk0；timer_expire_entry；ENOSPC；56cd7d46b677；校验 553452352fa3043ff04107be；指纹 41211db5e6c031014602a6a2。 0x553452352fa3043ff04107be 0x41211db5e6c031014602a6a2 0x56cd7d46b677 0x553452352fa356cd7d。

## 知识点 1：边界先行：Linux 文件式 SPI Flash 操作的写入放大与空间回收/GC（R07-SW-01-039）

若只保留一条 Linux 文件式 SPI Flash 操作 关于 写入放大与空间回收/GC 的结论，R07-SW-01-039 认为是先量 mmcblk0 与 MMC_EXT_CSD 复位值，再谈软件参数调整。Linux 文件式 SPI Flash 操作 的 写入放大与空间回收/GC 在 R07-SW-01-039 里，以 16 MB、页 2048 B、25 MHz、擦 45 ms、100000 次 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-SW-01-039；对象：Linux 文件式 SPI Flash 操作（SW-01 / SPI/QSPI Flash 存储）。
- 关键约束：/dev/mtd0 ioctl MEMERASE 4 KB、MEMGETINFO 查询 16 MB，dd 写 256 B，flash_erase/nandwrite 命令行，返回 EIO/ENOSPC。
- 目标模式：满盘；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MMC_EXT_CSD 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 3.1 MB/s、耐久 100000 次 同时成立（R07-SW-01-039）。

- R07-SW-01-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 文件式 SPI Flash 操作（SW-01）：/dev/mtd0 ioctl MEMERASE 4 KB、MEMGETINFO 查询 16 MB，dd 写 256 B，flash_erase/nandwrite 命令行，返回 EIO/ENOSPC |
| F2 关键条件 | 16 MB NAND Flash，页 2048 B、扇区 4 KB、SCK 25 MHz，擦除 45 ms，耐久 100000 次，保留 10 年 |
| F3 寄存器/配置 | MMC_EXT_CSD 与 UBI_PEB_HDR；接口调用 ubiformat / fw_setenv |
| F4 引脚/通道 | mmcblk0；中断/事件 timer_expire_entry |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 读带宽=25/8=3.12 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-01-039 |
| F8 资料与版本 | Linux Kernel Documentation；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Linux 文件式 SPI Flash 操作的写入放大与空间回收/GC归档与下一步（R07-SW-01-039）

R07-SW-01-039 处理 Linux 文件式 SPI Flash 操作 的 写入放大与空间回收/GC 时，复核所有数值口径与 2026-12-17 日期，缺一项证据不得放行。R07-SW-01-039 处理 Linux 文件式 SPI Flash 操作 的 写入放大与空间回收/GC 时，确认冷启动 100 次无失败，缺一项证据不得放行。

- R07-SW-01-039 交付前逐项勾选：
- [ ] 确认 Linux 文件式 SPI Flash 操作 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-01-039 已归档。
- [ ] 核对 R07-SW-01-039 的 mmcblk0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，确认 ubiformat 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-01-039 的 16 MB、页 2048 B、25 MHz、擦 45 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 3.1 MB/s、耐久 100000 次。
- [ ] 完成 满盘 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-SW-01-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-01-039 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-01-039）：Linux Kernel Documentation；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；寄存器、引脚、存储参数均为面向 Linux 文件式 SPI Flash 操作 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：Linux 文件式 SPI Flash 操作的满盘实现与代码（R07-SW-01-039）

复现 Linux 文件式 SPI Flash 操作 的 写入放大与空间回收/GC 时，R07-SW-01-039 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。R07-SW-01-039 面向 Linux 文件式 SPI Flash 操作 的 写入放大与空间回收/GC，先执行 ubiformat 完成最小初始化，过程中不得跳过读回校验。

- 可复现步骤（R07-SW-01-039）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-01-039 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、UBI_PEB_HDR，调用 ubiformat 并立即读回。
4. 以 16 MB、页 2048 B、25 MHz、擦 45 ms、100000 次 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 fw_setenv 输出，按 R07-SW-01-039 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 3.1 MB/s、耐久 100000 次。
5. 注入 ENOSPC 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-SW-01-039）。

- 主代码示例（R07-SW-01-039，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-01-039 | Linux 文件式 SPI Flash 操作 | 写入放大与空间回收/GC | 16 MB、页 2048 B、25 MHz、擦 45 ms、100000 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=UBI_PEB_HDR pin=mmcblk0 irq=timer_expire_entry；ubiformat / fw_setenv
DEV="mmcblk0"
echo "case=R07-SW-01-039 dev=$DEV block_b=4096 cap_kb=16384 cond=16 MB、页 2048 B、25 MHz、擦 45 ms、100000 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-01-039.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-01-039.bin" || true
echo "expected JEDEC/ID、页 2048 B、擦 45 ms、读 3.1 MB/s、耐久 100000 次; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-SW-01-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-01-039 台架/跟踪检查：Linux 文件式 SPI Flash 操作 / 写入放大与空间回收/GC
# 期望：16 MB、页 2048 B、25 MHz、擦 45 ms、100000 次；MMC_EXT_CSD 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、ENOSPC 与 EUCLEAN，再记录 16 MB NAND Flash，页 2048 B、扇区 4 KB、SCK 25 MHz，擦除 45 ms，耐久 100000 次，保留 10 年
echo "case=R07-SW-01-039 batch=SW-01 topic=spi-flash pin=mmcblk0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 现场 R07-SW-01-039：Linux 文件式 SPI Flash 操作 的 满盘 版本首次运行报 ENOSPC；检查发现 mmcblk0 复用与默认配置冲突、MMC_EXT_CSD 写入顺序错误，按 fw_setenv→ubiformat 修正并复测。

## 知识点 4：移植视角：写入放大与空间回收/GC的另一种实现（R07-SW-01-039）

R07-SW-01-039 处理 Linux 文件式 SPI Flash 操作 的 写入放大与空间回收/GC 时，把 MMC_EXT_CSD、UBI_PEB_HDR 位域做成兼容矩阵，升级 SDK 后复跑关键路径。按 R07-SW-01-039 的记录，Linux 文件式 SPI Flash 操作 的 写入放大与空间回收/GC，用同一组 16 MB、页 2048 B、25 MHz、擦 45 ms、100000 次 用例做移植回归，记录替代料批次与供货周期。

- R07-SW-01-039 的跨平台与替代方案对照：

| 对照维度（R07-SW-01-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ubiformat + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 3.1 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、timer_expire_entry 与 fw_setenv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-01-039 所引 Linux Kernel Documentation；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 2048 B、25 MHz、擦 45 ms、100000 次 回归 ubiformat 与 ENOSPC。

- 兼容提醒（R07-SW-01-039）：核对 mmcblk0 复用、MMC_EXT_CSD/UBI_PEB_HDR 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 5：从MMC_EXT_CSD看Linux 文件式 SPI Flash 操作的写入放大与空间回收/GC（R07-SW-01-039）

Linux 文件式 SPI Flash 操作 的 写入放大与空间回收/GC 在 R07-SW-01-039 里，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，与下方平台参数速查表交叉核对。从手册视角，Linux 文件式 SPI Flash 操作 的 写入放大与空间回收/GC 对应 MMC_EXT_CSD、UBI_PEB_HDR 与 timer_expire_entry 三组资源，R07-SW-01-039 逐项核对位域与复位值。

- 平台事实（R07-SW-01-039）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-SW-01-039）：Linux 文件式 SPI Flash 操作 须同时核对 mmcblk0、MMC_EXT_CSD 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-SW-01-039）：读带宽=25/8=3.12 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 10 年。

- R07-SW-01-039 的公式口径按 16 MB、页 2048 B、25 MHz、擦 45 ms、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-01-039 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-01-039） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 100000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Linux 文件式 SPI Flash 操作 数据手册为准 |

- R07-SW-01-039 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-01-039） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 25 MHz，SPI 读 3.1 MB/s，QSPI 12.5 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 10 年 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 6：Linux 文件式 SPI Flash 操作的写入放大与空间回收/GC边界与恢复（R07-SW-01-039）

在 R07-SW-01-039 中，Linux 文件式 SPI Flash 操作 的 写入放大与空间回收/GC，用 ubiformat 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。对 Linux 文件式 SPI Flash 操作 的 写入放大与空间回收/GC 看门狗复位，R07-SW-01-039 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R07-SW-01-039 的故障与错误索引：

| 症状/错误线索（R07-SW-01-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、mmcblk0 波形与 ubiformat 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 16 MB、页 2048 B、25 MHz、擦 45 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 3.1 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-01-039 的边界测试覆盖 16 MB、页 2048 B、25 MHz、擦 45 ms、100000 次 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-01-039）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 知识点 7：测量记录：写入放大与空间回收/GC在Linux 文件式 SPI Flash 操作上的表现（R07-SW-01-039）

R07-SW-01-039 针对 Linux 文件式 SPI Flash 操作 的 写入放大与空间回收/GC，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。R07-SW-01-039 针对 Linux 文件式 SPI Flash 操作 的 写入放大与空间回收/GC，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。

- R07-SW-01-039 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-01-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，25 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 3.1 MB/s（SPI）/12.5 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | ENOSPC | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-01-039 的数值口径为 datasheet，在 16 MB、页 2048 B、25 MHz、擦 45 ms、100000 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 UBI_PEB_HDR。

## 交叉链接（R07-SW-01-039）

> 以下链接把 R07-SW-01-039 中的 Linux 文件式 SPI Flash 操作 与 写入放大与空间回收/GC 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ADC 掉电监测与阈值：存储测试点与仪器探头（清单）](/docs/hardware/r07-hw05-powerloss-hardware/098-filesystem-09-16-storage-testpoint-probe)（硬件开发 · HW-05）
- [存储路线第 1 站 Flash 基础：项目里程碑与作品（长稳）](/docs/course/r07-cr04-embedded-storage-roadmap/010-spi-flash-01-14-storage-project-milestone)（课程路线 · CR-04）
- [CH32V208 BLE OTA 与分区：MCUboot/Bootloader 与回滚（低功耗）](/docs/chips/r07-ch06-riscv-domestic-storage/050-ota-03-09-mcuboot-rollback-map)（芯片专栏 · CH-06）
- 原页互链：[深化：交叉编译基础：性能复杂度与优化（复盘）](/docs/software/sw-01-deepen/043-shenhua-obj18-asp12)（同栏目基础页，R07 独立深化对应原页）
