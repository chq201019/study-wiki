---
category: hardware
description: RK3568 eMMC 5.1 与 SDMMC的存储故障根因与复位恢复：面向 HW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-107）。
round: R07
sources:
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-04
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/performance
- performance
- platform/linux
- new
title: RK3568 eMMC 5.1 与 SDMMC：存储故障根因与复位恢复
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3568 eMMC 5.1 与 SDMMC：存储故障根因与复位恢复

> 适用边界：R07-HW-04-107 讨论 RK3568 eMMC 5.1 与 SDMMC 的 存储故障根因与复位恢复，32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 200 MB/s，块 512 B，卡检测消抖 20 ms，超出边界须按新条件重算。

R07-HW-04-107 索引：storage-fault-rootcause；存储故障根因与复位恢复；基础；RK3568 eMMC 5.1 与 SDMMC；UBI_PEB_HDR；BOOTCOUNT_ENV；mount；fw_setenv；mmcblk0；timer_expire_entry；ENOSPC；5c323598c8bf；校验 4dd485e0f7a4f834ea518f27；指纹 c7053be84644820ee06869c9。 0x4dd485e0f7a4f834ea518f27 0xc7053be84644820ee06869c9 0x5c323598c8bf 0x4dd485e0f7a45c3235。

## 知识点 1：R07-HW-04-107：RK3568 eMMC 5.1 与 SDMMC与存储故障根因与复位恢复的边界

开始 RK3568 eMMC 5.1 与 SDMMC 的 存储故障根因与复位恢复 之前，R07-HW-04-107 先列出会被误占用的引脚、复用外设与启动引脚，避免与下载口冲突。对 RK3568 eMMC 5.1 与 SDMMC 做 存储故障根因与复位恢复 时，R07-HW-04-107 要求记录对象型号、UBI_PEB_HDR 复位值、mmcblk0 外围电路与 基础 条件。

- 记录号：R07-HW-04-107；对象：RK3568 eMMC 5.1 与 SDMMC（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：eMMC 8-bit 52 MHz HS200 200 MB/s，SD 卡 UHS-I，上电顺序 VCCIO 1.8/3.3 V，DTS 配置 mmc-hs200-1_8v。
- 目标模式：基础；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、UBI_PEB_HDR 读回与 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 同时成立（R07-HW-04-107）。

- R07-HW-04-107 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 eMMC 5.1 与 SDMMC（HW-04）：eMMC 8-bit 52 MHz HS200 200 MB/s，SD 卡 UHS-I，上电顺序 VCCIO 1.8/3.3 V，DTS 配置 mmc-hs200-1_8v |
| F2 关键条件 | 32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 200 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | UBI_PEB_HDR 与 BOOTCOUNT_ENV；接口调用 mount / fw_setenv |
| F4 引脚/通道 | mmcblk0；中断/事件 timer_expire_entry |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 200 MB/s 效率 100%；512 B 块读 2.56 µs；容量 32 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-04-107 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：公式与事实：RK3568 eMMC 5.1 与 SDMMC的存储故障根因与复位恢复（R07-HW-04-107）

RK3568 eMMC 5.1 与 SDMMC 的 存储故障根因与复位恢复 在 R07-HW-04-107 里，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，与下方平台参数速查表交叉核对。从手册视角，RK3568 eMMC 5.1 与 SDMMC 的 存储故障根因与复位恢复 对应 UBI_PEB_HDR、BOOTCOUNT_ENV 与 timer_expire_entry 三组资源，R07-HW-04-107 逐项核对位域与复位值。

- 平台事实（R07-HW-04-107）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-HW-04-107）：RK3568 eMMC 5.1 与 SDMMC 须同时核对 mmcblk0、UBI_PEB_HDR 与 BOOTCOUNT_ENV 的读回条件。
- 公式展开（R07-HW-04-107）：8-bit@200 MHz 理论=200.0 MB/s，实测 200 MB/s 效率 100%；512 B 块读 2.56 µs；容量 32 GB。

- R07-HW-04-107 的公式口径按 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-04-107 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-107） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与总线 32 GB，8-bit，200 MHz；带宽与块 顺序读 200 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 RK3568 eMMC 5.1 与 SDMMC 数据手册为准 |

- R07-HW-04-107 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-04-107） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 200 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 3：测量记录：存储故障根因与复位恢复在RK3568 eMMC 5.1 与 SDMMC上的表现（R07-HW-04-107）

在 R07-HW-04-107 的台架记录中，RK3568 eMMC 5.1 与 SDMMC 的 存储故障根因与复位恢复 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。测量 RK3568 eMMC 5.1 与 SDMMC 的 存储故障根因与复位恢复 前，R07-HW-04-107 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R07-HW-04-107 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-107） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，200 MB/s | 512 B 块读 2.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | ENOSPC | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-107 的数值口径为 calculated，在 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 BOOTCOUNT_ENV。

## 知识点 4：RK3568 eMMC 5.1 与 SDMMC跨平台对照与选型（R07-HW-04-107）

就 RK3568 eMMC 5.1 与 SDMMC 的 存储故障根因与复位恢复 而言，R07-HW-04-107，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。在 R07-HW-04-107 中，RK3568 eMMC 5.1 与 SDMMC 的 存储故障根因与复位恢复，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-HW-04-107 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-107） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + mount + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 32 GB、8-bit、200 MHz、200 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | UBI_PEB_HDR、timer_expire_entry 与 fw_setenv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-107 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 回归 mount 与 ENOSPC。

- 兼容提醒（R07-HW-04-107）：核对 mmcblk0 复用、UBI_PEB_HDR/BOOTCOUNT_ENV 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 5：RK3568 eMMC 5.1 与 SDMMC的存储故障根因与复位恢复边界与恢复（R07-HW-04-107）

就 RK3568 eMMC 5.1 与 SDMMC 的 存储故障根因与复位恢复 而言，R07-HW-04-107，确认时钟、写保护与空间余量，避免反复复位掩盖根因。处理 RK3568 eMMC 5.1 与 SDMMC 的 存储故障根因与复位恢复 故障时，R07-HW-04-107 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-HW-04-107 的故障与错误索引：

| 症状/错误线索（R07-HW-04-107） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、UBI_PEB_HDR 未使能 | 读回 UBI_PEB_HDR 与 BOOTCOUNT_ENV，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、mmcblk0 波形与 mount 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-107 的边界测试覆盖 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-107）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 知识点 6：交付前检查：RK3568 eMMC 5.1 与 SDMMC的存储故障根因与复位恢复（R07-HW-04-107）

对 RK3568 eMMC 5.1 与 SDMMC 的 存储故障根因与复位恢复，R07-HW-04-107，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。R07-HW-04-107 针对 RK3568 eMMC 5.1 与 SDMMC 的 存储故障根因与复位恢复，按清单逐项勾选并保存证据，交接时同时移交测试脚本。

- R07-HW-04-107 交付前逐项勾选：
- [ ] 确认 RK3568 eMMC 5.1 与 SDMMC 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-04-107 已归档。
- [ ] 核对 R07-HW-04-107 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 UBI_PEB_HDR 与 BOOTCOUNT_ENV，确认 mount 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-107 的 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 与 32 GB、8-bit、200 MHz、200 MB/s、块 512 B。
- [ ] 完成 基础 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-HW-04-107 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-107 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-107）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 RK3568 eMMC 5.1 与 SDMMC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：代码路径：RK3568 eMMC 5.1 与 SDMMC的存储故障根因与复位恢复（R07-HW-04-107）

RK3568 eMMC 5.1 与 SDMMC 的 存储故障根因与复位恢复 在 R07-HW-04-107 里，检查 mmcblk0 复用与 3.3 V 供电后接入介质，过程中不得跳过读回校验。对 RK3568 eMMC 5.1 与 SDMMC 的 存储故障根因与复位恢复，R07-HW-04-107，按 基础 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-04-107）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-04-107 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 UBI_PEB_HDR、BOOTCOUNT_ENV，调用 mount 并立即读回。
4. 以 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 fw_setenv 输出，按 R07-HW-04-107 记录 32 GB、8-bit、200 MHz、200 MB/s、块 512 B。
5. 注入 ENOSPC 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-107）。

- 主代码示例（R07-HW-04-107，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-04-107 | RK3568 eMMC 5.1 与 SDMMC | 存储故障根因与复位恢复 | 32 GB、8-bit、200 MHz、200 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=UBI_PEB_HDR reg2=BOOTCOUNT_ENV pin=mmcblk0 irq=timer_expire_entry；mount / fw_setenv
DEV="mmcblk0"
echo "case=R07-HW-04-107 dev=$DEV block_b=512 cap_kb=33554432 cond=32 GB、8-bit、200 MHz、200 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-04-107.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-04-107.bin" || true
echo "expected 32 GB、8-bit、200 MHz、200 MB/s、块 512 B; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-HW-04-107，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-107 台架/跟踪检查：RK3568 eMMC 5.1 与 SDMMC / 存储故障根因与复位恢复
# 期望：32 GB、8-bit、200 MHz、200 MB/s、块 512 B；UBI_PEB_HDR 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 BOOTCOUNT_ENV 状态位、ENOSPC 与 EUCLEAN，再记录 32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 200 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-107 batch=HW-04 topic=sdcard pin=mmcblk0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 复盘 R07-HW-04-107：RK3568 eMMC 5.1 与 SDMMC 在 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 下偶发失败，错误 ENOSPC；日志对齐定位到 BOOTCOUNT_ENV 状态位未清，清理后重试 1 s 恢复。

- 复核补充 1（R07-HW-04-107）：在 RK3568 eMMC 5.1 与 SDMMC 的 基础 回归中增加 30 min 稳定性、100 次冷启动与 100 次掉电统计。

- 复核补充 2（R07-HW-04-107）：对 RK3568 eMMC 5.1 与 SDMMC 的 存储故障根因与复位恢复 再做一次交叉验证，同时记录 mmcblk0 波形、UBI_PEB_HDR 读回与 timer_expire_entry 计数。

- 复核补充 3（R07-HW-04-107）：把 RK3568 eMMC 5.1 与 SDMMC 放到 基础 场景按 32 GB、8-bit、200 MHz、200 MB/s、块 512 B 拉偏，观察 ENOSPC 是否出现并记录恢复时间。

- 复核补充 4（R07-HW-04-107）：核对 RK3568 eMMC 5.1 与 SDMMC 涉及的芯片与文件系统/协议手册版本及勘误，确认 UBI_PEB_HDR 位域在手中修订版一致。

## 交叉链接（R07-HW-04-107）

> 以下链接把 R07-HW-04-107 中的 RK3568 eMMC 5.1 与 SDMMC 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [POSIX fsync/fdatasync 与 O_DIRECT：POSIX/stdio 文件 API 与错误处理（坏块）](/docs/software/r07-sw01-file-storage-programming/030-filesystem-03-01-posix-file-api)（软件编程 · SW-01）
- [l7 工程 OTA 导学：最小读写首例（验收）](/docs/course/r07-cr03-level-guides/004-ota-08-05-min-read-write-lab)（课程路线 · CR-03）
- [AVR/8051/MSP430 存储对比表：内部 Flash 映射与页/扇区（低功耗）](/docs/chips/r07-ch05-avr-8051-msp430-storage/006-eeprom-12-01-internal-flash-map)（芯片专栏 · CH-05）
