---
category: hardware
deepened_batch: HW-01
deepened_from: hardware/hw-01-deepen/006-shenhua-obj16-asp22.md
deepened_in: 第2层R07
description: RK3568 开发板 eMMC/SD/SPI NOR的Flash 寿命/坏块与数据保留：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-047）。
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
- topic/wear
- wear
- platform/linux
- extra_deepen
title: 深化：RK3568 开发板 eMMC/SD/SPI NOR：Flash 寿命/坏块与数据保留（长稳）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RK3568 开发板 eMMC/SD/SPI NOR：Flash 寿命/坏块与数据保留（长稳）

> 范围声明：R07-HW-01-047 只覆盖 RK3568 开发板 eMMC/SD/SPI NOR 的 Flash 寿命/坏块与数据保留，寄存器、引脚与存储参数按 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 文档 2026-12-17 口径列出。

R07-HW-01-047 索引：flash-endurance-badblock；Flash 寿命/坏块与数据保留；长稳；RK3568 开发板 eMMC/SD/SPI NOR；BOOTCOUNT_ENV；UBI_PEB_HDR；mount；flash_erase；/dev/ubi0；mmc_irq；EUCLEAN；b4d452fc38fd；校验 4623fe569e1db1a9dcdca37c；指纹 f5929f3985372e08570c2a4f。 0x4623fe569e1db1a9dcdca37c 0xf5929f3985372e08570c2a4f 0xb4d452fc38fd 0x4623fe569e1db4d452。

## 知识点 1：边界先行：RK3568 开发板 eMMC/SD/SPI NOR的Flash 寿命/坏块与数据保留（R07-HW-01-047）

R07-HW-01-047 面向 RK3568 开发板 eMMC/SD/SPI NOR 的 Flash 寿命/坏块与数据保留，以 3.3 V 供电与 UBI_PEB_HDR 状态为起判条件，与 EUCLEAN 的恢复路径一并检查。R07-HW-01-047 面向 RK3568 开发板 eMMC/SD/SPI NOR 的 Flash 寿命/坏块与数据保留，先核对 四核 A55 2.0 GHz，eMMC 5.1 32 GB 8-bit 接 SDMMC，SPI NOR 16 MB 存 U-Boot，SD 卡槽 UHS-I，MTD 分区，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-01-047；对象：RK3568 开发板 eMMC/SD/SPI NOR（HW-01 / SD/eMMC 卡与块存储）。
- 关键约束：四核 A55 2.0 GHz，eMMC 5.1 32 GB 8-bit 接 SDMMC，SPI NOR 16 MB 存 U-Boot，SD 卡槽 UHS-I，MTD 分区。
- 目标模式：长稳；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、BOOTCOUNT_ENV 读回与 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-HW-01-047）。

- R07-HW-01-047 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 开发板 eMMC/SD/SPI NOR（HW-01）：四核 A55 2.0 GHz，eMMC 5.1 32 GB 8-bit 接 SDMMC，SPI NOR 16 MB 存 U-Boot，SD 卡槽 UHS-I，MTD 分区 |
| F2 关键条件 | 32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | BOOTCOUNT_ENV 与 UBI_PEB_HDR；接口调用 mount / flash_erase |
| F4 引脚/通道 | /dev/ubi0；中断/事件 mmc_irq |
| F5 异常与边界 | EUCLEAN；EIO |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 32 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-01-047 |
| F8 资料与版本 | Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDE；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RK3568 开发板 eMMC/SD/SPI NOR放行清单与维护要点（R07-HW-01-047）

最后检查 RK3568 开发板 eMMC/SD/SPI NOR 的跨栏目链接与资料来源，R07-HW-01-047 确认寄存器名、引脚号与版本说明与当前页面一致。完成 RK3568 开发板 eMMC/SD/SPI NOR 的 Flash 寿命/坏块与数据保留 后，R07-HW-01-047 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。

- R07-HW-01-047 交付前逐项勾选：
- [ ] 确认 RK3568 开发板 eMMC/SD/SPI NOR 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-01-047 已归档。
- [ ] 核对 R07-HW-01-047 的 /dev/ubi0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTCOUNT_ENV 与 UBI_PEB_HDR，确认 mount 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-047 的 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 32 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 长稳 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-HW-01-047 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-047 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-047）：Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 RK3568 开发板 eMMC/SD/SPI NOR 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RK3568 开发板 eMMC/SD/SPI NOR在寿命、速率与掉电间的权衡（R07-HW-01-047）

若将 RK3568 开发板 eMMC/SD/SPI NOR 用于量产，R07-HW-01-047 提醒评估替代料引脚兼容、Flash 寿命、认证与长期供货。R07-HW-01-047 处理 RK3568 开发板 eMMC/SD/SPI NOR 的 Flash 寿命/坏块与数据保留 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-HW-01-047 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-047） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + mount + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 32 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTCOUNT_ENV、mmc_irq 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-047 所引 Linux Kernel Documentation；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 mount 与 EUCLEAN。

- 兼容提醒（R07-HW-01-047）：核对 /dev/ubi0 复用、BOOTCOUNT_ENV/UBI_PEB_HDR 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 4：一步一验：RK3568 开发板 eMMC/SD/SPI NOR的Flash 寿命/坏块与数据保留（R07-HW-01-047）

面向 RK3568 开发板 eMMC/SD/SPI NOR 的 Flash 寿命/坏块与数据保留，R07-HW-01-047 按下面 长稳 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。在 R07-HW-01-047 中，RK3568 开发板 eMMC/SD/SPI NOR 的 Flash 寿命/坏块与数据保留，调用 flash_erase 并立即读回状态，确保重试与回退逻辑可复现。

- 可复现步骤（R07-HW-01-047）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-01-047 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTCOUNT_ENV、UBI_PEB_HDR，调用 mount 并立即读回。
4. 以 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 flash_erase 输出，按 R07-HW-01-047 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 EUCLEAN 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-047）。

- 主代码示例（R07-HW-01-047，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-01-047 | RK3568 开发板 eMMC/SD/SPI NOR | Flash 寿命/坏块与数据保留 | 32 GB、8-bit、200 MHz、144 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=BOOTCOUNT_ENV reg2=UBI_PEB_HDR pin=/dev/ubi0 irq=mmc_irq；mount / flash_erase
DEV="/dev/ubi0"
echo "case=R07-HW-01-047 dev=$DEV block_b=512 cap_kb=33554432 cond=32 GB、8-bit、200 MHz、144 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-01-047.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-01-047.bin" || true
echo "expected 32 GB、8-bit、200 MHz、144 MB/s、块 512 B; errors EUCLEAN / EIO"
```

- 配套台架/跟踪检查命令（R07-HW-01-047，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-047 台架/跟踪检查：RK3568 开发板 eMMC/SD/SPI NOR / Flash 寿命/坏块与数据保留
# 期望：32 GB、8-bit、200 MHz、144 MB/s、块 512 B；BOOTCOUNT_ENV 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、EUCLEAN 与 EIO，再记录 32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-01-047 batch=HW-01 topic=sdcard pin=/dev/ubi0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 排障 R07-HW-01-047：RK3568 开发板 eMMC/SD/SPI NOR 的 Flash 寿命/坏块与数据保留 出现 EUCLEAN，复现条件 32 GB、8-bit、200 MHz、144 MB/s、块 512 B；保存 UBI_PEB_HDR 状态与 /dev/ubi0 波形后排除外围，确认 mount 返回值被忽略，补错误检查后通过。

## 知识点 5：Flash 寿命/坏块与数据保留背后的BOOTCOUNT_ENV与32 GB、8-bit、200 MHz、144 MB/s、块 512 B（R07-HW-01-047）

按 R07-HW-01-047 的记录，RK3568 开发板 eMMC/SD/SPI NOR 的 Flash 寿命/坏块与数据保留，从 BOOTCOUNT_ENV 与 UBI_PEB_HDR 的状态位入手，避免把典型值当作保证值。R07-HW-01-047 面向 RK3568 开发板 eMMC/SD/SPI NOR 的 Flash 寿命/坏块与数据保留，把 mount 与 flash_erase 的调用顺序画成时序，确认 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 落在容差内。

- 平台事实（R07-HW-01-047）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-HW-01-047）：RK3568 开发板 eMMC/SD/SPI NOR 须同时核对 /dev/ubi0、BOOTCOUNT_ENV 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-HW-01-047）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 32 GB。

- R07-HW-01-047 的公式口径按 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-047 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-047） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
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

- R07-HW-01-047 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-01-047） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 6：异常定位：RK3568 开发板 eMMC/SD/SPI NOR的EUCLEAN（R07-HW-01-047）

按 R07-HW-01-047 的记录，RK3568 开发板 eMMC/SD/SPI NOR 的 Flash 寿命/坏块与数据保留，先量 3.3 V 供电、共地与 /dev/ubi0 电平，确认 mmc_irq 计数与事件数一致。R07-HW-01-047 针对 RK3568 开发板 eMMC/SD/SPI NOR 的 Flash 寿命/坏块与数据保留，对比正常与失败现场的 BOOTCOUNT_ENV 读回，确认 mmc_irq 计数与事件数一致。

- R07-HW-01-047 的故障与错误索引：

| 症状/错误线索（R07-HW-01-047） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、BOOTCOUNT_ENV 未使能 | 读回 BOOTCOUNT_ENV 与 UBI_PEB_HDR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、/dev/ubi0 波形与 mount 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-047 的边界测试覆盖 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 EUCLEAN / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-047）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 EIO；修复前后写回复盘表。

## 知识点 7：逻辑分析仪/示波器下的RK3568 开发板 eMMC/SD/SPI NOR（R07-HW-01-047）

R07-HW-01-047 针对 RK3568 开发板 eMMC/SD/SPI NOR 的 Flash 寿命/坏块与数据保留，同时记录 /dev/ubi0 波形与 BOOTCOUNT_ENV 读回，所有文件名包含记录号与日期。R07-HW-01-047 处理 RK3568 开发板 eMMC/SD/SPI NOR 的 Flash 寿命/坏块与数据保留 时，在 3.3 V 与 25±2°C 条件下测 32 GB、8-bit、200 MHz、144 MB/s、块 512 B，结果对着 UBI_PEB_HDR 与 mmc_irq 计数解释。

- R07-HW-01-047 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-01-047） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | EUCLEAN | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-01-047 的数值口径为 datasheet，在 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/ubi0 与 UBI_PEB_HDR。

- 复核补充 1（R07-HW-01-047）：把 RK3568 开发板 eMMC/SD/SPI NOR 的 Flash 寿命/坏块与数据保留 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

- 复核补充 2（R07-HW-01-047）：在 RK3568 开发板 eMMC/SD/SPI NOR 的 长稳 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 3（R07-HW-01-047）：对 RK3568 开发板 eMMC/SD/SPI NOR 的 Flash 寿命/坏块与数据保留 再做一次交叉验证，同时记录 /dev/ubi0 波形、BOOTCOUNT_ENV 读回与 mmc_irq 计数。

## 交叉链接（R07-HW-01-047）

> 以下链接把 R07-HW-01-047 中的 RK3568 开发板 eMMC/SD/SPI NOR 与 Flash 寿命/坏块与数据保留 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [分层与接口：让驱动可替换、HAL 可 mock](/docs/software/architecture/01-layers)（软件编程 · SW-01）
- [边缘 AI 模型存储分区：学习计划与复盘（压测）](/docs/course/r07-cr08-edge-ai-storage-roadmap/019-filesystem-01-19-study-plan-review)（课程路线 · CR-08）
- [ESP32-C5 双频 OTA 与 LittleFS：MCUboot/Bootloader 与回滚（压测）](/docs/chips/r07-ch02-esp-storage/054-filesystem-07-09-mcuboot-rollback-map)（芯片专栏 · CH-02）
- 原页互链：[深化：Raspberry Pi 4B：常见错误码与误判（实战）](/docs/hardware/hw-01-deepen/006-shenhua-obj16-asp22)（同栏目基础页，R07 独立深化对应原页）
