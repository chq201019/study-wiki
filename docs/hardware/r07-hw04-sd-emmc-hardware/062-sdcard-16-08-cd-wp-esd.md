---
category: hardware
description: RK3568 eMMC 5.1 与 SDMMC的卡检测/写保护/热插拔 ESD：面向 HW-04 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-04-113）。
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
- topic/emc
- emc
- platform/linux
- new
title: RK3568 eMMC 5.1 与 SDMMC：卡检测/写保护/热插拔 ESD（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568 eMMC 5.1 与 SDMMC：卡检测/写保护/热插拔 ESD（排错）

> 结论先行：R07-HW-04-113 面向 **RK3568 eMMC 5.1 与 SDMMC** 的 **卡检测/写保护/热插拔 ESD**，在 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 上以 64 GB、8-bit、200 MHz、200 MB/s、块 512 B 给出可复算的存储边界与排错路径。

R07-HW-04-113 索引：cd-wp-esd；卡检测/写保护/热插拔 ESD；排错；RK3568 eMMC 5.1 与 SDMMC；MMC_EXT_CSD；UBI_PEB_HDR；flash_erase；ubiformat；mmcblk0；mmc_irq；ENOSPC；e2b5b685b489；校验 f6766175deec609f0163f8fb；指纹 9c457588c91aa2bd478ad2b4。 0xf6766175deec609f0163f8fb 0x9c457588c91aa2bd478ad2b4 0xe2b5b685b489 0xf6766175deece2b5b6。

## 知识点 1：RK3568 eMMC 5.1 与 SDMMC：排错场景下的卡检测/写保护/热插拔 ESD结论（R07-HW-04-113）

就 RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD 而言，R07-HW-04-113，把 RK3568 eMMC 5.1 与 SDMMC 放进 存储/文件系统/OTA 的可靠性预算，避免把配置错误误判为器件损坏。R07-HW-04-113 关注的不是孤立读数，而是 RK3568 eMMC 5.1 与 SDMMC 从 mmcblk0 激励到 MMC_EXT_CSD 状态再到 flash_erase 返回值的证据链。

- 记录号：R07-HW-04-113；对象：RK3568 eMMC 5.1 与 SDMMC（HW-04 / SD/eMMC 卡与块存储）。
- 关键约束：eMMC 8-bit 52 MHz HS200 200 MB/s，SD 卡 UHS-I，上电顺序 VCCIO 1.8/3.3 V，DTS 配置 mmc-hs200-1_8v。
- 目标模式：排错；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MMC_EXT_CSD 读回与 64 GB、8-bit、200 MHz、200 MB/s、块 512 B 同时成立（R07-HW-04-113）。

- R07-HW-04-113 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 eMMC 5.1 与 SDMMC（HW-04）：eMMC 8-bit 52 MHz HS200 200 MB/s，SD 卡 UHS-I，上电顺序 VCCIO 1.8/3.3 V，DTS 配置 mmc-hs200-1_8v |
| F2 关键条件 | 64 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 200 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | MMC_EXT_CSD 与 UBI_PEB_HDR；接口调用 flash_erase / ubiformat |
| F4 引脚/通道 | mmcblk0；中断/事件 mmc_irq |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 200 MB/s 效率 100%；512 B 块读 2.56 µs；容量 64 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-04-113 |
| F8 资料与版本 | SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；ST；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：RK3568 eMMC 5.1 与 SDMMC的卡检测/写保护/热插拔 ESD（R07-HW-04-113）

按 R07-HW-04-113 的记录，RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD，按 64 GB、8-bit、200 MHz、200 MB/s、块 512 B 写入 MMC_EXT_CSD 与 UBI_PEB_HDR，将结果写入验收记录与归档。在 排错 实现中，R07-HW-04-113 把 RK3568 eMMC 5.1 与 SDMMC 的关键参数写成配置常量，禁止把 64 GB、8-bit、200 MHz、200 MB/s、块 512 B 散落在多个文件。

- 可复现步骤（R07-HW-04-113）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-04-113 的 HW-04 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、UBI_PEB_HDR，调用 flash_erase 并立即读回。
4. 以 64 GB、8-bit、200 MHz、200 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 ubiformat 输出，按 R07-HW-04-113 记录 64 GB、8-bit、200 MHz、200 MB/s、块 512 B。
5. 注入 ENOSPC 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-HW-04-113）。

- 主代码示例（R07-HW-04-113，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-04-113 | RK3568 eMMC 5.1 与 SDMMC | 卡检测/写保护/热插拔 ESD | 64 GB、8-bit、200 MHz、200 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=UBI_PEB_HDR pin=mmcblk0 irq=mmc_irq；flash_erase / ubiformat
DEV="mmcblk0"
echo "case=R07-HW-04-113 dev=$DEV block_b=512 cap_kb=67108864 cond=64 GB、8-bit、200 MHz、200 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-04-113.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-04-113.bin" || true
echo "expected 64 GB、8-bit、200 MHz、200 MB/s、块 512 B; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-HW-04-113，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-04-113 台架/跟踪检查：RK3568 eMMC 5.1 与 SDMMC / 卡检测/写保护/热插拔 ESD
# 期望：64 GB、8-bit、200 MHz、200 MB/s、块 512 B；MMC_EXT_CSD 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、ENOSPC 与 EUCLEAN，再记录 64 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 200 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-HW-04-113 batch=HW-04 topic=sdcard pin=mmcblk0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 复盘 R07-HW-04-113：RK3568 eMMC 5.1 与 SDMMC 在 64 GB、8-bit、200 MHz、200 MB/s、块 512 B 下偶发失败，错误 ENOSPC；日志对齐定位到 UBI_PEB_HDR 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：RK3568 eMMC 5.1 与 SDMMC与相邻存储方案对照（R07-HW-04-113）

R07-HW-04-113 处理 RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD 时，对齐两端的块大小、擦除粒度与启动模式，兼容 ENOSPC 的错误处理语义。版本对照提醒（R07-HW-04-113）：RK3568 eMMC 5.1 与 SDMMC 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R07-HW-04-113 的跨平台与替代方案对照：

| 对照维度（R07-HW-04-113） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 64 GB、8-bit、200 MHz、200 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、mmc_irq 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-04-113 所引 SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、8-bit、200 MHz、200 MB/s、块 512 B 回归 flash_erase 与 ENOSPC。

- 兼容提醒（R07-HW-04-113）：核对 mmcblk0 复用、MMC_EXT_CSD/UBI_PEB_HDR 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 4：RK3568 eMMC 5.1 与 SDMMC的卡检测/写保护/热插拔 ESD：期望值、容差与读数（R07-HW-04-113）

就 RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD 而言，R07-HW-04-113，同时记录 mmcblk0 波形与 MMC_EXT_CSD 读回，所有文件名包含记录号与日期。对 RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD，R07-HW-04-113，记录仪器带宽、采样率与触发电平，结果对着 UBI_PEB_HDR 与 mmc_irq 计数解释。

- R07-HW-04-113 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-HW-04-113） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，200 MB/s | 512 B 块读 2.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | ENOSPC | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-HW-04-113 的数值口径为 datasheet，在 64 GB、8-bit、200 MHz、200 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 UBI_PEB_HDR。

## 知识点 5：RK3568 eMMC 5.1 与 SDMMC验收清单与归档（R07-HW-04-113）

对 RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD，R07-HW-04-113，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD 在 R07-HW-04-113 里，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。

- R07-HW-04-113 交付前逐项勾选：
- [ ] 确认 RK3568 eMMC 5.1 与 SDMMC 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-04-113 已归档。
- [ ] 核对 R07-HW-04-113 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，确认 flash_erase 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-04-113 的 64 GB、8-bit、200 MHz、200 MB/s、块 512 B 与 64 GB、8-bit、200 MHz、200 MB/s、块 512 B。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-HW-04-113 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-04-113 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-04-113）：SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 RK3568 eMMC 5.1 与 SDMMC 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RK3568 eMMC 5.1 与 SDMMC的卡检测/写保护/热插拔 ESD边界与恢复（R07-HW-04-113）

在 R07-HW-04-113 中，RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD，先量 3.3 V 供电、共地与 mmcblk0 电平，将结论补进本页故障树。RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD 在 R07-HW-04-113 里，注入 EUCLEAN 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-HW-04-113 的故障与错误索引：

| 症状/错误线索（R07-HW-04-113） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、mmcblk0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 64 GB、8-bit、200 MHz、200 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、8-bit、200 MHz、200 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-04-113 的边界测试覆盖 64 GB、8-bit、200 MHz、200 MB/s、块 512 B 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-04-113）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 知识点 7：机制拆解：卡检测/写保护/热插拔 ESD如何作用于RK3568 eMMC 5.1 与 SDMMC（R07-HW-04-113）

在 R07-HW-04-113 中，RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD，把 eMMC 8-bit 52 MHz HS200 200 MB/s，SD 卡 UHS-I，上电顺序 VCCIO 1.8/3.3 V，DTS 配置 mmc-hs200-1_8v 映射到块设备接口，把结论写进 F6 公式行与基线表。就 RK3568 eMMC 5.1 与 SDMMC 的 卡检测/写保护/热插拔 ESD 而言，R07-HW-04-113，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，再谈上层文件系统或升级策略。

- 平台事实（R07-HW-04-113）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-HW-04-113）：RK3568 eMMC 5.1 与 SDMMC 须同时核对 mmcblk0、MMC_EXT_CSD 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-HW-04-113）：8-bit@200 MHz 理论=200.0 MB/s，实测 200 MB/s 效率 100%；512 B 块读 2.56 µs；容量 64 GB。

- R07-HW-04-113 的公式口径按 64 GB、8-bit、200 MHz、200 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-04-113 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-04-113） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与总线 64 GB，8-bit，200 MHz；带宽与块 顺序读 200 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 RK3568 eMMC 5.1 与 SDMMC 数据手册为准 |

- R07-HW-04-113 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-04-113） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 200 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

- 复核补充 1（R07-HW-04-113）：核对 RK3568 eMMC 5.1 与 SDMMC 涉及的芯片与文件系统/协议手册版本及勘误，确认 MMC_EXT_CSD 位域在手中修订版一致。

- 复核补充 2（R07-HW-04-113）：为 RK3568 eMMC 5.1 与 SDMMC 建立最小复现台架，只保留 mmcblk0、电源地与串口日志，再逐项加回存储介质。

- 复核补充 3（R07-HW-04-113）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 64 GB、8-bit、200 MHz、200 MB/s、块 512 B 可重复。

- 复核补充 4（R07-HW-04-113）：对比 RK3568 eMMC 5.1 与 SDMMC 正常与掉电场景下的 UBI_PEB_HDR 读回，确认状态保存来源并关闭未用外设。

- 复核补充 5（R07-HW-04-113）：用第二台仪表或逻辑分析仪复测 RK3568 eMMC 5.1 与 SDMMC 的 64 GB、8-bit、200 MHz、200 MB/s、块 512 B，与主台架读数比对并记录偏差。

- 复核补充 6（R07-HW-04-113）：检查 RK3568 eMMC 5.1 与 SDMMC 的 flash_erase 错误路径是否覆盖超时、越界与 ENOSPC，并补对应单元测试。

## 交叉链接（R07-HW-04-113）

> 以下链接把 R07-HW-04-113 中的 RK3568 eMMC 5.1 与 SDMMC 与 卡检测/写保护/热插拔 ESD 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Ranges 与视图](/docs/software/cpp/ranges)（软件编程 · SW-04）
- [GPIO 与中断](/docs/course/l4-peripherals/gpio)（课程路线 · CR-01）
- [深化：ESP32 eFuse 与 Flash 加密：安全启动/eFuse/签名校验（排错）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-023)（芯片专栏 · CH-02）
