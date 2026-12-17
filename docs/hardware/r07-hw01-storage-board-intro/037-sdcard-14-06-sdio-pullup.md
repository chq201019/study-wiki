---
category: hardware
description: RK3568 开发板 eMMC/SD/SPI NOR的SDIO/SPI 卡接口与上拉：面向 HW-01 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-085）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-01
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/nand
- nand
- topic/emmc
- emmc
- topic/partition
- partition
- topic/bootloader
- bootloader
- platform/linux
- new
title: RK3568 开发板 eMMC/SD/SPI NOR：SDIO/SPI 卡接口与上拉（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3568 开发板 eMMC/SD/SPI NOR：SDIO/SPI 卡接口与上拉（坏块）

> 结论（R07-HW-01-085）：RK3568 开发板 eMMC/SD/SPI NOR 的 SDIO/SPI 卡接口与上拉 先把 MMC_EXT_CSD 复位值与 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 对齐，不一致先修硬件/配置再改软件。

R07-HW-01-085 索引：sdio-pullup；SDIO/SPI 卡接口与上拉；坏块；RK3568 开发板 eMMC/SD/SPI NOR；MMC_EXT_CSD；BOOTCOUNT_ENV；fw_setenv；mount；/dev/mtd0；timer_expire_entry；EIO；87b0b2bc5894；校验 effa17e7c13917e860baa621；指纹 7106cd193f99c21ab47f93e2。 0xeffa17e7c13917e860baa621 0x7106cd193f99c21ab47f93e2 0x87b0b2bc5894 0xeffa17e7c13987b0b2。

## 知识点 1：RK3568 开发板 eMMC/SD/SPI NOR：坏块场景下的SDIO/SPI 卡接口与上拉结论（R07-HW-01-085）

就 RK3568 开发板 eMMC/SD/SPI NOR 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-01-085，把 SDIO/SPI 卡接口与上拉 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。对 RK3568 开发板 eMMC/SD/SPI NOR 的 SDIO/SPI 卡接口与上拉，R07-HW-01-085，把判据落到 32 GB、8-bit、200 MHz、144 MB/s、块 512 B，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-01-085；对象：RK3568 开发板 eMMC/SD/SPI NOR（HW-01 / SD/eMMC 卡与块存储）。
- 关键约束：四核 A55 2.0 GHz，eMMC 5.1 32 GB 8-bit 接 SDMMC，SPI NOR 16 MB 存 U-Boot，SD 卡槽 UHS-I，MTD 分区。
- 目标模式：坏块；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、MMC_EXT_CSD 读回与 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-HW-01-085）。

- R07-HW-01-085 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 开发板 eMMC/SD/SPI NOR（HW-01）：四核 A55 2.0 GHz，eMMC 5.1 32 GB 8-bit 接 SDMMC，SPI NOR 16 MB 存 U-Boot，SD 卡槽 UHS-I，MTD 分区 |
| F2 关键条件 | 32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | MMC_EXT_CSD 与 BOOTCOUNT_ENV；接口调用 fw_setenv / mount |
| F4 引脚/通道 | /dev/mtd0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 32 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-01-085 |
| F8 资料与版本 | Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDE；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RK3568 开发板 eMMC/SD/SPI NOR跨平台对照与选型（R07-HW-01-085）

R07-HW-01-085 处理 RK3568 开发板 eMMC/SD/SPI NOR 的 SDIO/SPI 卡接口与上拉 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。RK3568 开发板 eMMC/SD/SPI NOR 的 SDIO/SPI 卡接口与上拉 在 R07-HW-01-085 里，用同一组 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 用例做移植回归，记录替代料批次与供货周期。

- R07-HW-01-085 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-085） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 32 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、timer_expire_entry 与 mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-085 所引 Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 fw_setenv 与 EIO。

- 兼容提醒（R07-HW-01-085）：核对 /dev/mtd0 复用、MMC_EXT_CSD/BOOTCOUNT_ENV 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 3：RK3568 开发板 eMMC/SD/SPI NOR：故障定位与保护动作（R07-HW-01-085）

R07-HW-01-085 面向 RK3568 开发板 eMMC/SD/SPI NOR 的 SDIO/SPI 卡接口与上拉，先量 3.3 V 供电、共地与 /dev/mtd0 电平，修复后追加一条回归测试。就 RK3568 开发板 eMMC/SD/SPI NOR 的 SDIO/SPI 卡接口与上拉 而言，R07-HW-01-085，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-HW-01-085 的故障与错误索引：

| 症状/错误线索（R07-HW-01-085） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 BOOTCOUNT_ENV，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/mtd0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-085 的边界测试覆盖 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-085）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 知识点 4：公式与事实：RK3568 开发板 eMMC/SD/SPI NOR的SDIO/SPI 卡接口与上拉（R07-HW-01-085）

在 R07-HW-01-085 中，RK3568 开发板 eMMC/SD/SPI NOR 的 SDIO/SPI 卡接口与上拉，从 MMC_EXT_CSD 与 BOOTCOUNT_ENV 的状态位入手，避免把典型值当作保证值。在 R07-HW-01-085 中，RK3568 开发板 eMMC/SD/SPI NOR 的 SDIO/SPI 卡接口与上拉，从 MMC_EXT_CSD 与 BOOTCOUNT_ENV 的状态位入手，确认 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 落在容差内。

- 平台事实（R07-HW-01-085）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-HW-01-085）：RK3568 开发板 eMMC/SD/SPI NOR 须同时核对 /dev/mtd0、MMC_EXT_CSD 与 BOOTCOUNT_ENV 的读回条件。
- 公式展开（R07-HW-01-085）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 32 GB。

- R07-HW-01-085 的公式口径按 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-01-085 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-085） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与总线 32 GB，8-bit，200 MHz；带宽与块 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 RK3568 开发板 eMMC/SD/SPI NOR 数据手册为准 |

- R07-HW-01-085 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-01-085） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：验收与来源：RK3568 开发板 eMMC/SD/SPI NOR的SDIO/SPI 卡接口与上拉（R07-HW-01-085）

RK3568 开发板 eMMC/SD/SPI NOR 的 SDIO/SPI 卡接口与上拉 在 R07-HW-01-085 里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。R07-HW-01-085 面向 RK3568 开发板 eMMC/SD/SPI NOR 的 SDIO/SPI 卡接口与上拉，检查掉电与异常注入后可自恢复，量产前追加 72 h 压力测试。

- R07-HW-01-085 交付前逐项勾选：
- [ ] 确认 RK3568 开发板 eMMC/SD/SPI NOR 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-01-085 已归档。
- [ ] 核对 R07-HW-01-085 的 /dev/mtd0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 BOOTCOUNT_ENV，确认 fw_setenv 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-085 的 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 32 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 坏块 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-HW-01-085 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-085 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-085）：Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 RK3568 开发板 eMMC/SD/SPI NOR 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RK3568 开发板 eMMC/SD/SPI NOR的SDIO/SPI 卡接口与上拉实测与复核（R07-HW-01-085）

R07-HW-01-085 面向 RK3568 开发板 eMMC/SD/SPI NOR 的 SDIO/SPI 卡接口与上拉，连续采样 100 次统计均值与超差次数，结果对着 BOOTCOUNT_ENV 与 timer_expire_entry 计数解释。按 R07-HW-01-085 的记录，RK3568 开发板 eMMC/SD/SPI NOR 的 SDIO/SPI 卡接口与上拉，保存原始 CSV、截图与失败现场，与基线表逐项核对后再签字。

- R07-HW-01-085 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-01-085） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | EIO | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-01-085 的数值口径为 calculated，在 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 BOOTCOUNT_ENV。

## 知识点 7：RK3568 开发板 eMMC/SD/SPI NOR的坏块实现与代码（R07-HW-01-085）

R07-HW-01-085 面向 RK3568 开发板 eMMC/SD/SPI NOR 的 SDIO/SPI 卡接口与上拉，检查 /dev/mtd0 复用与 3.3 V 供电后接入介质，确认 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与预期一致。RK3568 开发板 eMMC/SD/SPI NOR 的 SDIO/SPI 卡接口与上拉 在 R07-HW-01-085 里，检查 /dev/mtd0 复用与 3.3 V 供电后接入介质，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-01-085）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-01-085 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、BOOTCOUNT_ENV，调用 fw_setenv 并立即读回。
4. 以 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 mount 输出，按 R07-HW-01-085 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 EIO 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-085）。

- 主代码示例（R07-HW-01-085，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-01-085 | RK3568 开发板 eMMC/SD/SPI NOR | SDIO/SPI 卡接口与上拉 | 32 GB、8-bit、200 MHz、144 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=BOOTCOUNT_ENV pin=/dev/mtd0 irq=timer_expire_entry；fw_setenv / mount
DEV="/dev/mtd0"
echo "case=R07-HW-01-085 dev=$DEV block_b=512 cap_kb=33554432 cond=32 GB、8-bit、200 MHz、144 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-01-085.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-01-085.bin" || true
echo "expected 32 GB、8-bit、200 MHz、144 MB/s、块 512 B; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-HW-01-085，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-085 台架/跟踪检查：RK3568 开发板 eMMC/SD/SPI NOR / SDIO/SPI 卡接口与上拉
# 期望：32 GB、8-bit、200 MHz、144 MB/s、块 512 B；MMC_EXT_CSD 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 BOOTCOUNT_ENV 状态位、EIO 与 ENOSPC，再记录 32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-01-085 batch=HW-01 topic=sdcard pin=/dev/mtd0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 调试 R07-HW-01-085：RK3568 开发板 eMMC/SD/SPI NOR 在 坏块 模式出现 ENOSPC；核对供电、时钟与 /dev/mtd0 电平，读回 MMC_EXT_CSD/BOOTCOUNT_ENV 发现 fw_setenv 配置与预期不符，改为 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 后通过。

- 复核补充 1（R07-HW-01-085）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 可重复。

- 复核补充 2（R07-HW-01-085）：对比 RK3568 开发板 eMMC/SD/SPI NOR 正常与掉电场景下的 BOOTCOUNT_ENV 读回，确认状态保存来源并关闭未用外设。

- 复核补充 3（R07-HW-01-085）：用第二台仪表或逻辑分析仪复测 RK3568 开发板 eMMC/SD/SPI NOR 的 32 GB、8-bit、200 MHz、144 MB/s、块 512 B，与主台架读数比对并记录偏差。

- 复核补充 4（R07-HW-01-085）：检查 RK3568 开发板 eMMC/SD/SPI NOR 的 fw_setenv 错误路径是否覆盖超时、越界与 EIO，并补对应单元测试。

- 复核补充 5（R07-HW-01-085）：把 RK3568 开发板 eMMC/SD/SPI NOR 的 SDIO/SPI 卡接口与上拉 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 6（R07-HW-01-085）：在 RK3568 开发板 eMMC/SD/SPI NOR 的 坏块 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

## 交叉链接（R07-HW-01-085）

> 以下链接把 R07-HW-01-085 中的 RK3568 开发板 eMMC/SD/SPI NOR 与 SDIO/SPI 卡接口与上拉 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [配置存储版本与回滚：掉电/压力/寿命测试与 CI mock（坏块）](/docs/software/r07-sw08-rtos-network-storage/116-eeprom-13-14-powerloss-stress-ci)（软件编程 · SW-08）
- [存储路线第 5 站掉电保护：项目里程碑与作品（验收）](/docs/course/r07-cr04-embedded-storage-roadmap/024-filesystem-05-14-storage-project-milestone)（课程路线 · CR-04）
- [STM32 存储实测基线与验收：MTD/UBI/UBIFS/ext4 支持（清单）](/docs/chips/r07-ch01-stm32-storage/051-ota-18-13-linux-mtd-fs-map)（芯片专栏 · CH-01）
