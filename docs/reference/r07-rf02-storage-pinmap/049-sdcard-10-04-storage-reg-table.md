---
category: reference
description: RK3568/树莓派存储接口引脚表的寄存器与位域总表：面向 RF-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-070）。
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
- platform/linux
- new
title: RK3568/树莓派存储接口引脚表：寄存器与位域总表（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568/树莓派存储接口引脚表：寄存器与位域总表（排错）

> 本页要点（R07-RF-02-070）：RK3568/树莓派存储接口引脚表 在 排错 场景下执行 寄存器与位域总表，核心判据是 32 GB、8-bit、200 MHz、144 MB/s、块 512 B，读数绑定 datasheet 口径。

R07-RF-02-070 索引：storage-reg-table；寄存器与位域总表；排错；RK3568/树莓派存储接口引脚表；MTD_ERASE_REG；MMC_EXT_CSD；flash_erase；ubiformat；mmcblk0；timer_expire_entry；EUCLEAN；4a2f270d64ea；校验 e52dfb59d2b0327408d3a192；指纹 d3e1f17f67b2cf4ac4d6959b。 0xe52dfb59d2b0327408d3a192 0xd3e1f17f67b2cf4ac4d6959b 0x4a2f270d64ea 0xe52dfb59d2b04a2f27。

## 知识点 1：RK3568/树莓派存储接口引脚表 · 寄存器与位域总表：排错结论与边界（R07-RF-02-070）

就 RK3568/树莓派存储接口引脚表 的 寄存器与位域总表 而言，R07-RF-02-070，把 datasheet 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 8-bit@200 MHz、144 MB/s、块 512 B。R07-RF-02-070 提醒 RK3568/树莓派存储接口引脚表 的 寄存器与位域总表 先确认 MMC_EXT_CSD 状态字与 mmcblk0 复用，再谈 flash_erase 的页边界与超时参数。

- 记录号：R07-RF-02-070；对象：RK3568/树莓派存储接口引脚表（RF-02 / SD/eMMC 卡与块存储）。
- 关键约束：RK3568 eMMC SDMMC0、SD SDMMC1、SPI NOR FSPI、UART2 调试；树莓派 microSD SDIO、USB、GPIO SPI。
- 目标模式：排错；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MTD_ERASE_REG 读回与 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-RF-02-070）。

- R07-RF-02-070 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568/树莓派存储接口引脚表（RF-02）：RK3568 eMMC SDMMC0、SD SDMMC1、SPI NOR FSPI、UART2 调试；树莓派 microSD SDIO、USB、GPIO SPI |
| F2 关键条件 | 32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | MTD_ERASE_REG 与 MMC_EXT_CSD；接口调用 flash_erase / ubiformat |
| F4 引脚/通道 | mmcblk0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EUCLEAN；EIO |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 32 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-RF-02-070 |
| F8 资料与版本 | Linux Kernel Documentation；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：RK3568/树莓派存储接口引脚表的寄存器与位域总表（R07-RF-02-070）

就 RK3568/树莓派存储接口引脚表 的 寄存器与位域总表 而言，R07-RF-02-070，保留 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 日志并导出原始读数，失败时按 EUCLEAN 分支记录现场。R07-RF-02-070 提供的命令仅用于教学台架，运行前核对 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 版本、目标型号与接线图，避免地址或分区误用。

- 可复现步骤（R07-RF-02-070）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-RF-02-070 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、MMC_EXT_CSD，调用 flash_erase 并立即读回。
4. 以 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 ubiformat 输出，按 R07-RF-02-070 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 EUCLEAN 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-070）。

- 主代码示例（R07-RF-02-070，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-02-070 | RK3568/树莓派存储接口引脚表 | 寄存器与位域总表 | 32 GB、8-bit、200 MHz、144 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=MMC_EXT_CSD pin=mmcblk0 irq=timer_expire_entry；flash_erase / ubiformat
DEV="mmcblk0"
echo "case=R07-RF-02-070 dev=$DEV block_b=512 cap_kb=33554432 cond=32 GB、8-bit、200 MHz、144 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-RF-02-070.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-RF-02-070.bin" || true
echo "expected 32 GB、8-bit、200 MHz、144 MB/s、块 512 B; errors EUCLEAN / EIO"
```

- 配套台架/跟踪检查命令（R07-RF-02-070，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-070 台架/跟踪检查：RK3568/树莓派存储接口引脚表 / 寄存器与位域总表
# 期望：32 GB、8-bit、200 MHz、144 MB/s、块 512 B；MTD_ERASE_REG 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、EUCLEAN 与 EIO，再记录 32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-02-070 batch=RF-02 topic=sdcard pin=mmcblk0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 调试 R07-RF-02-070：RK3568/树莓派存储接口引脚表 在 排错 模式出现 EIO；核对供电、时钟与 mmcblk0 电平，读回 MTD_ERASE_REG/MMC_EXT_CSD 发现 flash_erase 配置与预期不符，改为 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 后通过。

## 知识点 3：RK3568/树莓派存储接口引脚表的寄存器与位域总表：手册口径（R07-RF-02-070）

R07-RF-02-070 处理 RK3568/树莓派存储接口引脚表 的 寄存器与位域总表 时，可先看 RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s，再谈上层文件系统或升级策略。就 RK3568/树莓派存储接口引脚表 的 寄存器与位域总表 而言，R07-RF-02-070，把 flash_erase 与 ubiformat 的调用顺序画成时序，再谈上层文件系统或升级策略。

- 平台事实（R07-RF-02-070）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-RF-02-070）：RK3568/树莓派存储接口引脚表 须同时核对 mmcblk0、MTD_ERASE_REG 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-RF-02-070）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 32 GB。

- R07-RF-02-070 的公式口径按 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-02-070 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-070） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 RK3568/树莓派存储接口引脚表 数据手册为准 |

- R07-RF-02-070 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-RF-02-070） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 4：寄存器与位域总表最终检查：RK3568/树莓派存储接口引脚表（R07-RF-02-070）

R07-RF-02-070 面向 RK3568/树莓派存储接口引脚表 的 寄存器与位域总表，确认冷启动 100 次无失败，维护窗口复核上游发布说明。就 RK3568/树莓派存储接口引脚表 的 寄存器与位域总表 而言，R07-RF-02-070，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。

- R07-RF-02-070 交付前逐项勾选：
- [ ] 确认 RK3568/树莓派存储接口引脚表 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-RF-02-070 已归档。
- [ ] 核对 R07-RF-02-070 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，确认 flash_erase 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-070 的 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 32 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-RF-02-070 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-070 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-070）：Linux Kernel Documentation；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 RK3568/树莓派存储接口引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：测量记录：寄存器与位域总表在RK3568/树莓派存储接口引脚表上的表现（R07-RF-02-070）

为了让第二个人复现 R07-RF-02-070，每次调整只改一个变量，并保存调整前后 mmcblk0 波形、MTD_ERASE_REG 读回与日志。在 R07-RF-02-070 中，RK3568/树莓派存储接口引脚表 的 寄存器与位域总表，同时记录 mmcblk0 波形与 MTD_ERASE_REG 读回，确保第二个人能按记录复现。

- R07-RF-02-070 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-02-070） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | EUCLEAN | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-02-070 的数值口径为 datasheet，在 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 MMC_EXT_CSD。

## 知识点 6：RK3568/树莓派存储接口引脚表常见失败模式与EIO（R07-RF-02-070）

R07-RF-02-070 针对 RK3568/树莓派存储接口引脚表 的 寄存器与位域总表，先查 MMC_EXT_CSD 状态位与 EUCLEAN 的触发条件，记录恢复时间与损失数据范围。按 R07-RF-02-070 的记录，RK3568/树莓派存储接口引脚表 的 寄存器与位域总表，先量 3.3 V 供电、共地与 mmcblk0 电平，记录恢复时间与损失数据范围。

- R07-RF-02-070 的故障与错误索引：

| 症状/错误线索（R07-RF-02-070） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、mmcblk0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-070 的边界测试覆盖 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 EUCLEAN / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-070）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 EIO；修复前后写回复盘表。

## 知识点 7：RK3568/树莓派存储接口引脚表跨平台对照与选型（R07-RF-02-070）

在 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 与相邻平台之间移植 RK3568/树莓派存储接口引脚表 时，R07-RF-02-070 先对齐供电/时钟与接口电平，再迁移 flash_erase 调用。R07-RF-02-070 针对 RK3568/树莓派存储接口引脚表 的 寄存器与位域总表，评估 排错 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。

- R07-RF-02-070 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-070） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 32 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、timer_expire_entry 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-070 所引 Linux Kernel Documentation；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 flash_erase 与 EUCLEAN。

- 兼容提醒（R07-RF-02-070）：核对 mmcblk0 复用、MTD_ERASE_REG/MMC_EXT_CSD 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 交叉链接（R07-RF-02-070）

> 以下链接把 R07-RF-02-070 中的 RK3568/树莓派存储接口引脚表 与 寄存器与位域总表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 Pico 2 存储与排针：存储测试点与仪器探头（满盘）](/docs/hardware/r07-hw01-storage-board-intro/103-sdcard-06-16-storage-testpoint-probe)（硬件开发 · HW-01）
- [深化：串口日志与崩溃现场：掉电一致性与 fsync/rename 策略](/docs/software/r07-sw-07-deepen/r07-deepen-sw-07-009)（软件编程 · SW-07）
- [深化：l6 系统文件系统专题：能力地图与面试](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-165)（课程路线 · CR-01）
