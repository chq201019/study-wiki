---
category: reference
description: RK3568/树莓派存储接口引脚表的寄存器与位域总表：面向 RF-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-032）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-02
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/powerloss
- powerloss
- platform/linux
- new
title: RK3568/树莓派存储接口引脚表：寄存器与位域总表（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568/树莓派存储接口引脚表：寄存器与位域总表（掉电）

> 先看结论：RK3568/树莓派存储接口引脚表 做 寄存器与位域总表 时，先量 mmcblk0 与 64 GB、8-bit、200 MHz、144 MB/s、块 512 B，再读 MMC_EXT_CSD/UBI_PEB_HDR 确认配置已生效（R07-RF-02-032）。

R07-RF-02-032 索引：storage-reg-table；寄存器与位域总表；掉电；RK3568/树莓派存储接口引脚表；MMC_EXT_CSD；UBI_PEB_HDR；fw_setenv；mount；mmcblk0；nand_irq；EIO；13c8586e847b；校验 d8bddb3bffa5ce7d089f04a7；指纹 6d2c350e821a4c9a6fe1f46b。 0xd8bddb3bffa5ce7d089f04a7 0x6d2c350e821a4c9a6fe1f46b 0x13c8586e847b 0xd8bddb3bffa513c858。

## 知识点 1：寄存器与位域总表落点：RK3568/树莓派存储接口引脚表判定口径（R07-RF-02-032）

按 R07-RF-02-032 的记录，RK3568/树莓派存储接口引脚表 的 寄存器与位域总表，先固定 mmcblk0 电平与 MMC_EXT_CSD 复位值，与 EIO 的恢复路径一并检查。R07-RF-02-032 处理 RK3568/树莓派存储接口引脚表 的 寄存器与位域总表 时，把 RK3568/树莓派存储接口引脚表 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 8-bit@200 MHz、144 MB/s、块 512 B。

- 记录号：R07-RF-02-032；对象：RK3568/树莓派存储接口引脚表（RF-02 / SD/eMMC 卡与块存储）。
- 关键约束：RK3568 eMMC SDMMC0、SD SDMMC1、SPI NOR FSPI、UART2 调试；树莓派 microSD SDIO、USB、GPIO SPI。
- 目标模式：掉电；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MMC_EXT_CSD 读回与 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-RF-02-032）。

- R07-RF-02-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568/树莓派存储接口引脚表（RF-02）：RK3568 eMMC SDMMC0、SD SDMMC1、SPI NOR FSPI、UART2 调试；树莓派 microSD SDIO、USB、GPIO SPI |
| F2 关键条件 | 64 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | MMC_EXT_CSD 与 UBI_PEB_HDR；接口调用 fw_setenv / mount |
| F4 引脚/通道 | mmcblk0；中断/事件 nand_irq |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 64 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-RF-02-032 |
| F8 资料与版本 | Linux Kernel Documentation；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：寄存器与位域总表实操：RK3568/树莓派存储接口引脚表接线与初始化（R07-RF-02-032）

R07-RF-02-032 针对 RK3568/树莓派存储接口引脚表 的 寄存器与位域总表，按 掉电 模式组织配置与校验步骤，完成后用 ENOSPC 注入边界测试。按 R07-RF-02-032 的记录，RK3568/树莓派存储接口引脚表 的 寄存器与位域总表，调用 mount 并立即读回状态，参考主代码围栏中的画像命名。

- 可复现步骤（R07-RF-02-032）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-RF-02-032 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、UBI_PEB_HDR，调用 fw_setenv 并立即读回。
4. 以 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 mount 输出，按 R07-RF-02-032 记录 64 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 EIO 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-032）。

- 主代码示例（R07-RF-02-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-02-032 | RK3568/树莓派存储接口引脚表 | 寄存器与位域总表 | 64 GB、8-bit、200 MHz、144 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=UBI_PEB_HDR pin=mmcblk0 irq=nand_irq；fw_setenv / mount
DEV="mmcblk0"
echo "case=R07-RF-02-032 dev=$DEV block_b=512 cap_kb=67108864 cond=64 GB、8-bit、200 MHz、144 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-RF-02-032.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-RF-02-032.bin" || true
echo "expected 64 GB、8-bit、200 MHz、144 MB/s、块 512 B; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-RF-02-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-032 台架/跟踪检查：RK3568/树莓派存储接口引脚表 / 寄存器与位域总表
# 期望：64 GB、8-bit、200 MHz、144 MB/s、块 512 B；MMC_EXT_CSD 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、EIO 与 ENOSPC，再记录 64 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-02-032 batch=RF-02 topic=sdcard pin=mmcblk0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 排障 R07-RF-02-032：RK3568/树莓派存储接口引脚表 的 寄存器与位域总表 出现 EIO，复现条件 64 GB、8-bit、200 MHz、144 MB/s、块 512 B；保存 UBI_PEB_HDR 状态与 mmcblk0 波形后排除外围，确认 fw_setenv 返回值被忽略，补错误检查后通过。

## 知识点 3：RK3568/树莓派存储接口引脚表的掉电版本差异与兼容（R07-RF-02-032）

在 R07-RF-02-032 中，RK3568/树莓派存储接口引脚表 的 寄存器与位域总表，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。R07-RF-02-032 处理 RK3568/树莓派存储接口引脚表 的 寄存器与位域总表 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-RF-02-032 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 64 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、nand_irq 与 mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-032 所引 Linux Kernel Documentation；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 fw_setenv 与 EIO。

- 兼容提醒（R07-RF-02-032）：核对 mmcblk0 复用、MMC_EXT_CSD/UBI_PEB_HDR 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 4：RK3568/树莓派存储接口引脚表常见失败模式与ENOSPC（R07-RF-02-032）

R07-RF-02-032 针对 RK3568/树莓派存储接口引脚表 的 寄存器与位域总表，先查 UBI_PEB_HDR 状态位与 EIO 的触发条件，记录恢复时间与损失数据范围。RK3568/树莓派存储接口引脚表 的 寄存器与位域总表 在 R07-RF-02-032 里，先量 3.3 V 供电、共地与 mmcblk0 电平，避免反复复位掩盖根因。

- R07-RF-02-032 的故障与错误索引：

| 症状/错误线索（R07-RF-02-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、mmcblk0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-032 的边界测试覆盖 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-032）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 知识点 5：寄存器与位域总表最终检查：RK3568/树莓派存储接口引脚表（R07-RF-02-032）

对 RK3568/树莓派存储接口引脚表 的 寄存器与位域总表，R07-RF-02-032，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。R07-RF-02-032 处理 RK3568/树莓派存储接口引脚表 的 寄存器与位域总表 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-RF-02-032 交付前逐项勾选：
- [ ] 确认 RK3568/树莓派存储接口引脚表 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-RF-02-032 已归档。
- [ ] 核对 R07-RF-02-032 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，确认 fw_setenv 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-032 的 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 64 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 掉电 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-RF-02-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-032 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-032）：Linux Kernel Documentation；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 RK3568/树莓派存储接口引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：台架复核：RK3568/树莓派存储接口引脚表的寄存器与位域总表（R07-RF-02-032）

复核 RK3568/树莓派存储接口引脚表 的 寄存器与位域总表 时，R07-RF-02-032 对照 Linux Kernel Documentation；Espressif ESP-IDF Programming Guide v5.5 核对版本与测试条件，确认数值适用于 2026-12-17。验收 RK3568/树莓派存储接口引脚表 的 寄存器与位域总表 时，R07-RF-02-032 至少连续采样 100 次并统计均值、峰峰值与超差次数，原始数据归档。

- R07-RF-02-032 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-02-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | EIO | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-02-032 的数值口径为 datasheet，在 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 UBI_PEB_HDR。

## 知识点 7：RK3568/树莓派存储接口引脚表原理与寄存器与位域总表机制（R07-RF-02-032）

RK3568/树莓派存储接口引脚表 的 寄存器与位域总表 在 R07-RF-02-032 里，把 树莓派 microSD SDIO、USB、GPIO SPI 映射到块设备接口，并保留 3.3 V 与 25±2°C 条件。就 RK3568/树莓派存储接口引脚表 的 寄存器与位域总表 而言，R07-RF-02-032，从 MMC_EXT_CSD 与 UBI_PEB_HDR 的状态位入手，这样能解释 EIO 的出现条件。

- 平台事实（R07-RF-02-032）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-RF-02-032）：RK3568/树莓派存储接口引脚表 须同时核对 mmcblk0、MMC_EXT_CSD 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-RF-02-032）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 64 GB。

- R07-RF-02-032 的公式口径按 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-02-032 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-032） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与总线 64 GB，8-bit，200 MHz；带宽与块 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 RK3568/树莓派存储接口引脚表 数据手册为准 |

- R07-RF-02-032 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-RF-02-032） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接（R07-RF-02-032）

> 以下链接把 R07-RF-02-032 中的 RK3568/树莓派存储接口引脚表 与 寄存器与位域总表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [05 浏览与操作文件](/docs/hardware/linux-basics/05-files)（硬件开发 · HW-06）
- [picotool 读写 RP2040 Flash：二进制格式与序列化落盘（校验）](/docs/software/r07-sw09-host-tools-flashing/064-ota-04-02-binary-format-persist)（软件编程 · SW-09）
- [存储路线项目 1 数据记录仪：接线与电平检查（高速）](/docs/course/r07-cr04-embedded-storage-roadmap/029-filesystem-09-04-wiring-level-check)（课程路线 · CR-04）
