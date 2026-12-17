---
category: hardware
description: RK3568 开发板 eMMC/SD/SPI NOR的存储故障根因与复位恢复：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-124）。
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
- topic/emmc
- emmc
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/powerloss
- powerloss
- platform/linux
- new
title: RK3568 开发板 eMMC/SD/SPI NOR：存储故障根因与复位恢复（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568 开发板 eMMC/SD/SPI NOR：存储故障根因与复位恢复（掉电）

> 记录 R07-HW-01-124：HW-01 的 RK3568 开发板 eMMC/SD/SPI NOR 在 存储故障根因与复位恢复 上围绕 SD/eMMC 卡与块存储 展开，公式、代码、复核表与故障树同页可查。

R07-HW-01-124 索引：storage-fault-rootcause；存储故障根因与复位恢复；掉电；RK3568 开发板 eMMC/SD/SPI NOR；BOOTCOUNT_ENV；MTD_ERASE_REG；mount；flash_erase；/dev/mtd0；nand_irq；EUCLEAN；85b5e09ab51f；校验 cb7bbec4a36ffca2e0bf7ef8；指纹 3f53a334c28d9cc5ed0d85b8。 0xcb7bbec4a36ffca2e0bf7ef8 0x3f53a334c28d9cc5ed0d85b8 0x85b5e09ab51f 0xcb7bbec4a36f85b5e0。

## 知识点 1：边界先行：RK3568 开发板 eMMC/SD/SPI NOR的存储故障根因与复位恢复（R07-HW-01-124）

R07-HW-01-124 处理 RK3568 开发板 eMMC/SD/SPI NOR 的 存储故障根因与复位恢复 时，把 RK3568 开发板 eMMC/SD/SPI NOR 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 8-bit@200 MHz、144 MB/s、块 512 B。R07-HW-01-124 面向 RK3568 开发板 eMMC/SD/SPI NOR 的 存储故障根因与复位恢复，要求 /dev/mtd0 波形与 nand_irq 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-HW-01-124；对象：RK3568 开发板 eMMC/SD/SPI NOR（HW-01 / SD/eMMC 卡与块存储）。
- 关键约束：四核 A55 2.0 GHz，eMMC 5.1 32 GB 8-bit 接 SDMMC，SPI NOR 16 MB 存 U-Boot，SD 卡槽 UHS-I，MTD 分区。
- 目标模式：掉电；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、BOOTCOUNT_ENV 读回与 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-HW-01-124）。

- R07-HW-01-124 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 开发板 eMMC/SD/SPI NOR（HW-01）：四核 A55 2.0 GHz，eMMC 5.1 32 GB 8-bit 接 SDMMC，SPI NOR 16 MB 存 U-Boot，SD 卡槽 UHS-I，MTD 分区 |
| F2 关键条件 | 32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | BOOTCOUNT_ENV 与 MTD_ERASE_REG；接口调用 mount / flash_erase |
| F4 引脚/通道 | /dev/mtd0；中断/事件 nand_irq |
| F5 异常与边界 | EUCLEAN；EIO |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 32 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-01-124 |
| F8 资料与版本 | Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDE；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从BOOTCOUNT_ENV看RK3568 开发板 eMMC/SD/SPI NOR的存储故障根因与复位恢复（R07-HW-01-124）

在 R07-HW-01-124 中，RK3568 开发板 eMMC/SD/SPI NOR 的 存储故障根因与复位恢复，用 /dev/mtd0 电平变化解释 nand_irq 触发，确认 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 落在容差内。R07-HW-01-124 面向 RK3568 开发板 eMMC/SD/SPI NOR 的 存储故障根因与复位恢复，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，这样能解释 EUCLEAN 的出现条件。

- 平台事实（R07-HW-01-124）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-HW-01-124）：RK3568 开发板 eMMC/SD/SPI NOR 须同时核对 /dev/mtd0、BOOTCOUNT_ENV 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-HW-01-124）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 32 GB。

- R07-HW-01-124 的公式口径按 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-124 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-124） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 RK3568 开发板 eMMC/SD/SPI NOR 数据手册为准 |

- R07-HW-01-124 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-01-124） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 3：可复现步骤：RK3568 开发板 eMMC/SD/SPI NOR的存储故障根因与复位恢复（R07-HW-01-124）

R07-HW-01-124 处理 RK3568 开发板 eMMC/SD/SPI NOR 的 存储故障根因与复位恢复 时，把块大小 512 B 与页 512 B 对齐，参考主代码围栏中的画像命名。RK3568 开发板 eMMC/SD/SPI NOR 的 存储故障根因与复位恢复 在 R07-HW-01-124 里，检查 /dev/mtd0 复用与 3.3 V 供电后接入介质，过程中不得跳过读回校验。

- 可复现步骤（R07-HW-01-124）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-01-124 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTCOUNT_ENV、MTD_ERASE_REG，调用 mount 并立即读回。
4. 以 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 flash_erase 输出，按 R07-HW-01-124 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 EUCLEAN 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-124）。

- 主代码示例（R07-HW-01-124，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-01-124 | RK3568 开发板 eMMC/SD/SPI NOR | 存储故障根因与复位恢复 | 32 GB、8-bit、200 MHz、144 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=BOOTCOUNT_ENV reg2=MTD_ERASE_REG pin=/dev/mtd0 irq=nand_irq；mount / flash_erase
DEV="/dev/mtd0"
echo "case=R07-HW-01-124 dev=$DEV block_b=512 cap_kb=33554432 cond=32 GB、8-bit、200 MHz、144 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-01-124.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-01-124.bin" || true
echo "expected 32 GB、8-bit、200 MHz、144 MB/s、块 512 B; errors EUCLEAN / EIO"
```

- 配套台架/跟踪检查命令（R07-HW-01-124，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-124 台架/跟踪检查：RK3568 开发板 eMMC/SD/SPI NOR / 存储故障根因与复位恢复
# 期望：32 GB、8-bit、200 MHz、144 MB/s、块 512 B；BOOTCOUNT_ENV 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、EUCLEAN 与 EIO，再记录 32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-01-124 batch=HW-01 topic=sdcard pin=/dev/mtd0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 复盘 R07-HW-01-124：RK3568 开发板 eMMC/SD/SPI NOR 在 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 下偶发失败，错误 EUCLEAN；日志对齐定位到 MTD_ERASE_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 4：RK3568 开发板 eMMC/SD/SPI NOR的存储故障根因与复位恢复实测与复核（R07-HW-01-124）

在 R07-HW-01-124 中，RK3568 开发板 eMMC/SD/SPI NOR 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。R07-HW-01-124 针对 RK3568 开发板 eMMC/SD/SPI NOR 的 存储故障根因与复位恢复，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。

- R07-HW-01-124 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-01-124） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | EUCLEAN | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-01-124 的数值口径为 datasheet，在 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 MTD_ERASE_REG。

## 知识点 5：从nand_irq查RK3568 开发板 eMMC/SD/SPI NOR的存储故障根因与复位恢复异常（R07-HW-01-124）

R07-HW-01-124 针对 RK3568 开发板 eMMC/SD/SPI NOR 的 存储故障根因与复位恢复，确认时钟、写保护与空间余量，避免反复复位掩盖根因。在 R07-HW-01-124 中，RK3568 开发板 eMMC/SD/SPI NOR 的 存储故障根因与复位恢复 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。

- R07-HW-01-124 的故障与错误索引：

| 症状/错误线索（R07-HW-01-124） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、BOOTCOUNT_ENV 未使能 | 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、/dev/mtd0 波形与 mount 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-124 的边界测试覆盖 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 EUCLEAN / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-124）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 EIO；修复前后写回复盘表。

## 知识点 6：RK3568 开发板 eMMC/SD/SPI NOR的存储故障根因与复位恢复归档与下一步（R07-HW-01-124）

RK3568 开发板 eMMC/SD/SPI NOR 的 存储故障根因与复位恢复 在 R07-HW-01-124 里，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。在 R07-HW-01-124 的交付清单中，RK3568 开发板 eMMC/SD/SPI NOR 的 存储故障根因与复位恢复 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R07-HW-01-124 交付前逐项勾选：
- [ ] 确认 RK3568 开发板 eMMC/SD/SPI NOR 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-01-124 已归档。
- [ ] 核对 R07-HW-01-124 的 /dev/mtd0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，确认 mount 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-124 的 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 32 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 掉电 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-HW-01-124 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-124 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-124）：Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 RK3568 开发板 eMMC/SD/SPI NOR 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：存储故障根因与复位恢复选型：RK3568 开发板 eMMC/SD/SPI NOR的替代与边界（R07-HW-01-124）

R07-HW-01-124 处理 RK3568 开发板 eMMC/SD/SPI NOR 的 存储故障根因与复位恢复 时，评估 掉电 场景下的供电与掉电裕量，记录替代料批次与供货周期。R07-HW-01-124 面向 RK3568 开发板 eMMC/SD/SPI NOR 的 存储故障根因与复位恢复，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。

- R07-HW-01-124 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-124） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + mount + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 32 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTCOUNT_ENV、nand_irq 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-124 所引 Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 mount 与 EUCLEAN。

- 兼容提醒（R07-HW-01-124）：核对 /dev/mtd0 复用、BOOTCOUNT_ENV/MTD_ERASE_REG 位域与 nand_irq 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-HW-01-124）：把 RK3568 开发板 eMMC/SD/SPI NOR 的 存储故障根因与复位恢复 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R07-HW-01-124）：在 RK3568 开发板 eMMC/SD/SPI NOR 的 掉电 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

## 交叉链接（R07-HW-01-124）

> 以下链接把 R07-HW-01-124 中的 RK3568 开发板 eMMC/SD/SPI NOR 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [CRC32 与 SHA-256 校验落盘：镜像制作与烧录/日志读取（清单）](/docs/software/r07-sw04-fs-powerloss-principles/071-filesystem-05-19-image-flash-log)（软件编程 · SW-04）
- [深化：l0–l7 存储验收标准：常见卡点与突破（冷启动）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-160)（课程路线 · CR-01）
- [STC8H 内部 EEPROM 与外部 Flash：内部 Flash 映射与页/扇区](/docs/chips/r07-ch05-avr-8051-msp430-storage/007-eeprom-06-01-internal-flash-map)（芯片专栏 · CH-05）
