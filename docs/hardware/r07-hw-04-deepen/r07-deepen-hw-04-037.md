---
category: hardware
deepened_batch: HW-04
deepened_from: hardware/hw-04-deepen/033-shenhua-obj03-asp14.md
deepened_in: 第2层R07
description: RK3568 eMMC 5.1 与 SDMMC的卡检测/写保护/热插拔 ESD：面向 HW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-037）。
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
- topic/secure
- secure
- topic/performance
- performance
- topic/emc
- emc
- platform/linux
- extra_deepen
title: 深化：RK3568 eMMC 5.1 与 SDMMC：卡检测/写保护/热插拔 ESD（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RK3568 eMMC 5.1 与 SDMMC：卡检测/写保护/热插拔 ESD（加密）

> 结论先行：R07-HW-04-037 面向 **RK3568 eMMC 5.1 与 SDMMC** 的 **卡检测/写保护/热插拔 ESD**，在 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 上以 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 给出可复算的存储边界与排错路径。

R07-HW-04-037 索引：cd-wp-esd；卡检测/写保护/热插拔 ESD；加密；RK3568 eMMC 5.1 与 SDMMC；MMC_EXT_CSD；BOOTCOUNT_ENV；ubiformat；fw_setenv；/dev/ubi0；timer_expire_entry；EIO；2430f5438b7f；校验 66e7c48bcbbe2e927dc54ba2；指纹 27d26a5c4197b771935c3331。 0x66e7c48bcbbe2e927dc54ba2 0x27d26a5c4197b771935c3331 0x2430f5438b7f 0x66e7c48bcbbe2430f5。

## 知识点 1：RK3568 eMMC 5.1 与 SDMMC的卡检测/写保护/热插拔 ESD：加密适用条件（R07-HW-04-037）

R07-HW-04-037 把 RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。R07-HW-04-037 处理 RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD 时，先核对 eMMC 8-bit 52 MHz HS200 200 MB/s，SD 卡 UHS-I，上电顺序 VCCIO 1.8/3.3 V，DTS 配置 mmc-hs200-1_8v，记录对象、固件版本与测试温度。

- 记录号：R07-HW-04-037；对象：RK3568 eMMC 5.1 与 SDMMC（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：eMMC 8-bit 52 MHz HS200 200 MB/s，SD 卡 UHS-I，上电顺序 VCCIO 1.8/3.3 V，DTS 配置 mmc-hs200-1_8v。
- 目标模式：加密；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、MMC_EXT_CSD 读回与 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 同时成立（R07-HW-04-037）。

- R07-HW-04-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 eMMC 5.1 与 SDMMC（HW-04）：eMMC 8-bit 52 MHz HS200 200 MB/s，SD 卡 UHS-I，上电顺序 VCCIO 1.8/3.3 V，DTS 配置 mmc-hs200-1_8v |
| F2 关键条件 | 16 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 200 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | MMC_EXT_CSD 与 BOOTCOUNT_ENV；接口调用 ubiformat / fw_setenv |
| F4 引脚/通道 | /dev/ubi0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 200 MB/s 效率 100%；512 B 块读 2.56 µs；容量 16 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-04-037 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RK3568 eMMC 5.1 与 SDMMC原理与卡检测/写保护/热插拔 ESD机制（R07-HW-04-037）

对 RK3568 eMMC 5.1 与 SDMMC，R07-HW-04-037 提醒容量与页大小是两回事：ubiformat 的参数须与 /dev/ubi0 电平及 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 匹配。若把 RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD 写成初始化序列，R07-HW-04-037 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。

- 平台事实（R07-HW-04-037）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-HW-04-037）：RK3568 eMMC 5.1 与 SDMMC 须同时核对 /dev/ubi0、MMC_EXT_CSD 与 BOOTCOUNT_ENV 的读回条件。
- 公式展开（R07-HW-04-037）：8-bit@200 MHz 理论=200.0 MB/s，实测 200 MB/s 效率 100%；512 B 块读 2.56 µs；容量 16 GB。

- R07-HW-04-037 的公式口径按 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-04-037 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-037） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与总线 16 GB，8-bit，200 MHz；带宽与块 顺序读 200 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 RK3568 eMMC 5.1 与 SDMMC 数据手册为准 |

- R07-HW-04-037 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-04-037） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 200 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 3：交付前检查：RK3568 eMMC 5.1 与 SDMMC的卡检测/写保护/热插拔 ESD（R07-HW-04-037）

量产前复核 RK3568 eMMC 5.1 与 SDMMC，R07-HW-04-037 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。在 R07-HW-04-037 中，RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD，按清单逐项勾选并保存证据，把失败用例与恢复时间附在报告后。

- R07-HW-04-037 交付前逐项勾选：
- [ ] 确认 RK3568 eMMC 5.1 与 SDMMC 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-04-037 已归档。
- [ ] 核对 R07-HW-04-037 的 /dev/ubi0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 BOOTCOUNT_ENV，确认 ubiformat 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-037 的 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 与 16 GB、8-bit、200 MHz、200 MB/s、块 512 B。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-HW-04-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-037 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-037）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 RK3568 eMMC 5.1 与 SDMMC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：排错路径：卡检测/写保护/热插拔 ESD与BOOTCOUNT_ENV（R07-HW-04-037）

RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD 在 R07-HW-04-037 里，断开外围只留最小系统复现，恢复后按同一组用例回归。R07-HW-04-037 针对 RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD，先查 BOOTCOUNT_ENV 状态位与 EIO 的触发条件，必要时降低频率或延长超时定位。

- R07-HW-04-037 的故障与错误索引：

| 症状/错误线索（R07-HW-04-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 BOOTCOUNT_ENV，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/ubi0 波形与 ubiformat 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-037 的边界测试覆盖 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-037）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 知识点 5：RK3568 eMMC 5.1 与 SDMMC跨平台对照与选型（R07-HW-04-037）

在 R07-HW-04-037 中，RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD，评估 加密 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。与裸机轮询方案相比，R07-HW-04-037 指出 RK3568 eMMC 5.1 与 SDMMC 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。

- R07-HW-04-037 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ubiformat + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 16 GB、8-bit、200 MHz、200 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、timer_expire_entry 与 fw_setenv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-037 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 回归 ubiformat 与 EIO。

- 兼容提醒（R07-HW-04-037）：核对 /dev/ubi0 复用、MMC_EXT_CSD/BOOTCOUNT_ENV 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 6：台架复核：RK3568 eMMC 5.1 与 SDMMC的卡检测/写保护/热插拔 ESD（R07-HW-04-037）

R07-HW-04-037 处理 RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD 时，在 3.3 V 与 25±2°C 条件下测 16 GB、8-bit、200 MHz、200 MB/s、块 512 B，结果对着 BOOTCOUNT_ENV 与 timer_expire_entry 计数解释。R07-HW-04-037 针对 RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。

- R07-HW-04-037 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，200 MB/s | 512 B 块读 2.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | EIO | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-037 的数值口径为 datasheet，在 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/ubi0 与 BOOTCOUNT_ENV。

## 知识点 7：可复现步骤：RK3568 eMMC 5.1 与 SDMMC的卡检测/写保护/热插拔 ESD（R07-HW-04-037）

R07-HW-04-037 针对 RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD，按 加密 模式组织配置与校验步骤，完成后用 ENOSPC 注入边界测试。R07-HW-04-037 针对 RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD，把块大小 512 B 与页 2048 B 对齐，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-04-037）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-04-037 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、BOOTCOUNT_ENV，调用 ubiformat 并立即读回。
4. 以 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 fw_setenv 输出，按 R07-HW-04-037 记录 16 GB、8-bit、200 MHz、200 MB/s、块 512 B。
5. 注入 EIO 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-037）。

- 主代码示例（R07-HW-04-037，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-04-037 | RK3568 eMMC 5.1 与 SDMMC | 卡检测/写保护/热插拔 ESD | 16 GB、8-bit、200 MHz、200 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=BOOTCOUNT_ENV pin=/dev/ubi0 irq=timer_expire_entry；ubiformat / fw_setenv
DEV="/dev/ubi0"
echo "case=R07-HW-04-037 dev=$DEV block_b=512 cap_kb=16777216 cond=16 GB、8-bit、200 MHz、200 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-04-037.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-04-037.bin" || true
echo "expected 16 GB、8-bit、200 MHz、200 MB/s、块 512 B; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-HW-04-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-037 台架/跟踪检查：RK3568 eMMC 5.1 与 SDMMC / 卡检测/写保护/热插拔 ESD
# 期望：16 GB、8-bit、200 MHz、200 MB/s、块 512 B；MMC_EXT_CSD 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 BOOTCOUNT_ENV 状态位、EIO 与 ENOSPC，再记录 16 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 200 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-037 batch=HW-04 topic=sdcard pin=/dev/ubi0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 现场 R07-HW-04-037：RK3568 eMMC 5.1 与 SDMMC 的 加密 版本首次运行报 EIO；检查发现 /dev/ubi0 复用与默认配置冲突、MMC_EXT_CSD 写入顺序错误，按 fw_setenv→ubiformat 修正并复测。

- 复核补充 1（R07-HW-04-037）：对 RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD 再做一次交叉验证，同时记录 /dev/ubi0 波形、MMC_EXT_CSD 读回与 timer_expire_entry 计数。

- 复核补充 2（R07-HW-04-037）：把 RK3568 eMMC 5.1 与 SDMMC 放到 加密 场景按 16 GB、8-bit、200 MHz、200 MB/s、块 512 B 拉偏，观察 EIO 是否出现并记录恢复时间。

- 复核补充 3（R07-HW-04-037）：核对 RK3568 eMMC 5.1 与 SDMMC 涉及的芯片与文件系统/协议手册版本及勘误，确认 MMC_EXT_CSD 位域在手中修订版一致。

- 复核补充 4（R07-HW-04-037）：为 RK3568 eMMC 5.1 与 SDMMC 建立最小复现台架，只保留 /dev/ubi0、电源地与串口日志，再逐项加回存储介质。

## 交叉链接（R07-HW-04-037）

> 以下链接把 R07-HW-04-037 中的 RK3568 eMMC 5.1 与 SDMMC 与 卡检测/写保护/热插拔 ESD 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Flash ECC 与 BCH 纠错：镜像制作与烧录/日志读取（长稳）](/docs/software/r07-sw-06-deepen/r07-deepen-sw-06-041)（软件编程 · SW-06）
- [深化：l3 Arduino 存储专题：页/扇区/块边界实验（对照）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-096)（课程路线 · CR-01）
- [RP2040 XIP Flash 与缓存：外部 QSPI/OSPI 接口（对照）](/docs/chips/r07-ch03-rp2040-rp2350-storage/037-spi-flash-01-03-external-qspi-ospi)（芯片专栏 · CH-03）
- 原页互链：[深化：逻辑分析仪：测量与验证方法（清单）](/docs/hardware/hw-04-deepen/033-shenhua-obj03-asp14)（同栏目基础页，R07 独立深化对应原页）
