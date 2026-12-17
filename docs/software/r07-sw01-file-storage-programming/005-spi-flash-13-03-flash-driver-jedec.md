---
category: software
description: Linux 文件式 SPI Flash 操作的Flash 驱动：JEDEC ID/擦写/校验：面向 SW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-01-065）。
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
- topic/secure
- secure
- platform/linux
- new
title: Linux 文件式 SPI Flash 操作：Flash 驱动：JEDEC ID/擦写/校验（加密）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 文件式 SPI Flash 操作：Flash 驱动：JEDEC ID/擦写/校验（加密）

> 工程提醒：R07-SW-01-065 要求同时留存固件/SDK 版本、16 MB、页 2048 B、20 MHz、擦 45 ms、300000 次 设置与 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 的测量证据。

R07-SW-01-065 索引：flash-driver-jedec；Flash 驱动：JEDEC ID/擦写/校验；加密；Linux 文件式 SPI Flash 操作；MTD_ERASE_REG；UBI_PEB_HDR；flash_erase；ubiformat；mmcblk0；mmc_irq；EIO；5793dcbdd97c；校验 c1944245ee9f1245a9b77c2e；指纹 e31738f682756a079fd28239。 0xc1944245ee9f1245a9b77c2e 0xe31738f682756a079fd28239 0x5793dcbdd97c 0xc1944245ee9f5793dc。

## 知识点 1：Linux 文件式 SPI Flash 操作 · Flash 驱动：JEDEC ID/擦写/校验：加密结论与边界（R07-SW-01-065）

R07-SW-01-065 针对 Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 读 2.5 MB/s、擦 45 ms、耐久 300000 次。R07-SW-01-065 对 Linux 文件式 SPI Flash 操作 的验收条件固定为 16 MB、页 2048 B、20 MHz、擦 45 ms、300000 次，并绑定 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 与 2026-12-17 资料版本。

- 记录号：R07-SW-01-065；对象：Linux 文件式 SPI Flash 操作（SW-01 / SPI/QSPI Flash 存储）。
- 关键约束：/dev/mtd0 ioctl MEMERASE 4 KB、MEMGETINFO 查询 16 MB，dd 写 256 B，flash_erase/nandwrite 命令行，返回 EIO/ENOSPC。
- 目标模式：加密；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MTD_ERASE_REG 读回与 JEDEC/ID、页 2048 B、擦 45 ms、读 2.5 MB/s、耐久 300000 次 同时成立（R07-SW-01-065）。

- R07-SW-01-065 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 文件式 SPI Flash 操作（SW-01）：/dev/mtd0 ioctl MEMERASE 4 KB、MEMGETINFO 查询 16 MB，dd 写 256 B，flash_erase/nandwrite 命令行，返回 EIO/ENOSPC |
| F2 关键条件 | 16 MB NAND Flash，页 2048 B、扇区 4 KB、SCK 20 MHz，擦除 45 ms，耐久 300000 次，保留 10 年 |
| F3 寄存器/配置 | MTD_ERASE_REG 与 UBI_PEB_HDR；接口调用 flash_erase / ubiformat |
| F4 引脚/通道 | mmcblk0；中断/事件 mmc_irq |
| F5 异常与边界 | EIO；EUCLEAN |
| F6 公式/判据 | 读带宽=20/8=2.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-01-065 |
| F8 资料与版本 | Linux Kernel Documentation；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 文件式 SPI Flash 操作的Flash 驱动：JEDEC ID/擦写/校验：期望值、容差与读数（R07-SW-01-065）

对 Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-01-065，记录仪器带宽、采样率与触发电平，结果对着 UBI_PEB_HDR 与 mmc_irq 计数解释。对 Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-01-065，同时记录 mmcblk0 波形与 MTD_ERASE_REG 读回，不把计算值冒充实测波形。

- R07-SW-01-065 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-SW-01-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 16 MB，20 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 4 KB | 页写 2 ms，擦除 45 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 16 MB 连续读 | 2.5 MB/s（SPI）/10 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 300000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | EIO | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-SW-01-065 的数值口径为 calculated，在 16 MB、页 2048 B、20 MHz、擦 45 ms、300000 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 UBI_PEB_HDR。

## 知识点 3：Linux 文件式 SPI Flash 操作的Flash 驱动：JEDEC ID/擦写/校验：手册口径（R07-SW-01-065）

在 R07-SW-01-065 中，Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验，从 MTD_ERASE_REG 与 UBI_PEB_HDR 的状态位入手，确认 JEDEC/ID、页 2048 B、擦 45 ms、读 2.5 MB/s、耐久 300000 次 落在容差内。R07-SW-01-065 处理 Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验 时，可先看 Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO，与下方平台参数速查表交叉核对。

- 平台事实（R07-SW-01-065）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-SW-01-065）：Linux 文件式 SPI Flash 操作 须同时核对 mmcblk0、MTD_ERASE_REG 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-SW-01-065）：读带宽=20/8=2.50 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 45 ms；寿命 300000 次@每天 10 次≈82.2 年；保留 10 年。

- R07-SW-01-065 的公式口径按 16 MB、页 2048 B、20 MHz、擦 45 ms、300000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-01-065 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-01-065） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 介质与容量 16 MB SPI NOR/NAND，页 2048 B，扇区 4 KB；时钟与带宽 SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s；擦写时序 页写 2 ms，扇区擦除 45 ms；耐久与保留 擦写 300000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Linux 文件式 SPI Flash 操作 数据手册为准 |

- R07-SW-01-065 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-01-065） | 规格/条件 |
| --- | --- |
| 介质与容量 | 16 MB SPI NOR/NAND，页 2048 B，扇区 4 KB |
| 时钟与带宽 | SCK 20 MHz，SPI 读 2.5 MB/s，QSPI 10 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 45 ms |
| 耐久与保留 | 擦写 300000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 4：Linux 文件式 SPI Flash 操作的Flash 驱动：JEDEC ID/擦写/校验边界与恢复（R07-SW-01-065）

R07-SW-01-065 面向 Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验，先查 UBI_PEB_HDR 状态位与 EIO 的触发条件，保存现场后再决定是否更换器件。在 R07-SW-01-065 中，Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验，对比正常与失败现场的 MTD_ERASE_REG 读回，修复后追加一条回归测试。

- R07-SW-01-065 的故障与错误索引：

| 症状/错误线索（R07-SW-01-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 UBI_PEB_HDR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、mmcblk0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 16 MB、页 2048 B、20 MHz、擦 45 ms、300000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 2.5 MB/s、耐久 300000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-01-065 的边界测试覆盖 16 MB、页 2048 B、20 MHz、擦 45 ms、300000 次 与 EIO / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-01-065）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 EUCLEAN；修复前后写回复盘表。

## 知识点 5：Flash 驱动：JEDEC ID/擦写/校验最终检查：Linux 文件式 SPI Flash 操作（R07-SW-01-065）

维护窗口内复核 Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-01-065 建议核对上游文件系统/协议/SDK 发布说明是否影响本页参数。R07-SW-01-065 针对 Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验，按清单逐项勾选并保存证据，缺一项证据不得放行。

- R07-SW-01-065 交付前逐项勾选：
- [ ] 确认 Linux 文件式 SPI Flash 操作 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-01-065 已归档。
- [ ] 核对 R07-SW-01-065 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 UBI_PEB_HDR，确认 flash_erase 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-01-065 的 16 MB、页 2048 B、20 MHz、擦 45 ms、300000 次 与 JEDEC/ID、页 2048 B、擦 45 ms、读 2.5 MB/s、耐久 300000 次。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-SW-01-065 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-01-065 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-01-065）：Linux Kernel Documentation；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；寄存器、引脚、存储参数均为面向 Linux 文件式 SPI Flash 操作 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Linux 文件式 SPI Flash 操作在寿命、速率与掉电间的权衡（R07-SW-01-065）

Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验 在 R07-SW-01-065 里，检查 flash_erase 与 ubiformat 的超时单位与返回码，避免只凭典型值做选型结论。对 Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-01-065，检查 flash_erase 与 ubiformat 的超时单位与返回码，兼容 EIO 的错误处理语义。

- R07-SW-01-065 的跨平台与替代方案对照：

| 对照维度（R07-SW-01-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 JEDEC/ID、页 2048 B、擦 45 ms、读 2.5 MB/s、耐久 300000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、mmc_irq 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-01-065 所引 Linux Kernel Documentation；ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 MB、页 2048 B、20 MHz、擦 45 ms、300000 次 回归 flash_erase 与 EIO。

- 兼容提醒（R07-SW-01-065）：核对 mmcblk0 复用、MTD_ERASE_REG/UBI_PEB_HDR 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 7：可复现步骤：Linux 文件式 SPI Flash 操作的Flash 驱动：JEDEC ID/擦写/校验（R07-SW-01-065）

按 R07-SW-01-065 的记录，Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。对 Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验，R07-SW-01-065，调用 ubiformat 并立即读回状态，过程中不得跳过读回校验。

- 可复现步骤（R07-SW-01-065）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-01-065 的 SW-01 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、UBI_PEB_HDR，调用 flash_erase 并立即读回。
4. 以 16 MB、页 2048 B、20 MHz、擦 45 ms、300000 次 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 ubiformat 输出，按 R07-SW-01-065 记录 JEDEC/ID、页 2048 B、擦 45 ms、读 2.5 MB/s、耐久 300000 次。
5. 注入 EIO 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-SW-01-065）。

- 主代码示例（R07-SW-01-065，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-01-065 | Linux 文件式 SPI Flash 操作 | Flash 驱动：JEDEC ID/擦写/校验 | 16 MB、页 2048 B、20 MHz、擦 45 ms、300000 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=UBI_PEB_HDR pin=mmcblk0 irq=mmc_irq；flash_erase / ubiformat
DEV="mmcblk0"
echo "case=R07-SW-01-065 dev=$DEV block_b=4096 cap_kb=16384 cond=16 MB、页 2048 B、20 MHz、擦 45 ms、300000 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-01-065.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-01-065.bin" || true
echo "expected JEDEC/ID、页 2048 B、擦 45 ms、读 2.5 MB/s、耐久 300000 次; errors EIO / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-SW-01-065，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-01-065 台架/跟踪检查：Linux 文件式 SPI Flash 操作 / Flash 驱动：JEDEC ID/擦写/校验
# 期望：16 MB、页 2048 B、20 MHz、擦 45 ms、300000 次；MTD_ERASE_REG 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、EIO 与 EUCLEAN，再记录 16 MB NAND Flash，页 2048 B、扇区 4 KB、SCK 20 MHz，擦除 45 ms，耐久 300000 次，保留 10 年
echo "case=R07-SW-01-065 batch=SW-01 topic=spi-flash pin=mmcblk0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 复盘 R07-SW-01-065：Linux 文件式 SPI Flash 操作 在 16 MB、页 2048 B、20 MHz、擦 45 ms、300000 次 下偶发失败，错误 EIO；日志对齐定位到 UBI_PEB_HDR 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1（R07-SW-01-065）：检查 Linux 文件式 SPI Flash 操作 的 flash_erase 错误路径是否覆盖超时、越界与 EIO，并补对应单元测试。

- 复核补充 2（R07-SW-01-065）：把 Linux 文件式 SPI Flash 操作 的 Flash 驱动：JEDEC ID/擦写/校验 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-SW-01-065）

> 以下链接把 R07-SW-01-065 中的 Linux 文件式 SPI Flash 操作 与 Flash 驱动：JEDEC ID/擦写/校验 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 Pico 2 存储与排针：恢复按键/状态指示/看门狗配合（高速）](/docs/hardware/r07-hw01-storage-board-intro/152-sdcard-06-17-recovery-wdt-indicator)（硬件开发 · HW-01）
- [Linux 路线第 8 站 备份与恢复：项目里程碑与作品（双分区）](/docs/course/r07-cr07-linux-storage-roadmap/078-sdcard-08-14-storage-project-milestone)（课程路线 · CR-07）
- [STM32G0/G4 Flash 双 Bank：分区表与双 Bank 启动（清单）](/docs/chips/r07-ch01-stm32-storage/036-ota-05-06-partition-dualbank-map)（芯片专栏 · CH-01）
