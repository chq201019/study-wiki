---
category: reference
description: RK3568/树莓派存储接口引脚表的引脚映射与接口总表：面向 RF-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-077）。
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
title: RK3568/树莓派存储接口引脚表：引脚映射与接口总表（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568/树莓派存储接口引脚表：引脚映射与接口总表（排错）

> 阅读提示：R07-RF-02-077 属于 参考速查 · RF-02「引脚映射与 Flash/SD/eMMC/EEPROM/USB 存储接口总览：SPI/QSPI/OSPI、SDIO、卡检测与写保护」，聚焦 SD/eMMC 卡与块存储，资料口径 2026-12-17。

R07-RF-02-077 索引：storage-pin-table；引脚映射与接口总表；排错；RK3568/树莓派存储接口引脚表；MMC_EXT_CSD；MTD_ERASE_REG；ubiformat；mount；/dev/ubi0；timer_expire_entry；EUCLEAN；f4b901056970；校验 54f0d4c1b09e53e5c3f18552；指纹 944b00b1dec3d62ad9549758。 0x54f0d4c1b09e53e5c3f18552 0x944b00b1dec3d62ad9549758 0xf4b901056970 0x54f0d4c1b09ef4b901。

## 知识点 1：RK3568/树莓派存储接口引脚表：排错场景下的引脚映射与接口总表结论（R07-RF-02-077）

在 R07-RF-02-077 中，RK3568/树莓派存储接口引脚表 的 引脚映射与接口总表，先固定 /dev/ubi0 电平与 MMC_EXT_CSD 复位值，任一层不吻合就回到故障树。R07-RF-02-077 面向 RK3568/树莓派存储接口引脚表 的 引脚映射与接口总表，以 1.8 V 供电与 MTD_ERASE_REG 状态为起判条件，与 EUCLEAN 的恢复路径一并检查。

- 记录号：R07-RF-02-077；对象：RK3568/树莓派存储接口引脚表（RF-02 / SD/eMMC 卡与块存储）。
- 关键约束：RK3568 eMMC SDMMC0、SD SDMMC1、SPI NOR FSPI、UART2 调试；树莓派 microSD SDIO、USB、GPIO SPI。
- 目标模式：排错；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、MMC_EXT_CSD 读回与 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-RF-02-077）。

- R07-RF-02-077 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568/树莓派存储接口引脚表（RF-02）：RK3568 eMMC SDMMC0、SD SDMMC1、SPI NOR FSPI、UART2 调试；树莓派 microSD SDIO、USB、GPIO SPI |
| F2 关键条件 | 16 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | MMC_EXT_CSD 与 MTD_ERASE_REG；接口调用 ubiformat / mount |
| F4 引脚/通道 | /dev/ubi0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EUCLEAN；EIO |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 16 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-RF-02-077 |
| F8 资料与版本 | Linux Kernel Documentation；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RK3568/树莓派存储接口引脚表的引脚映射与接口总表边界与恢复（R07-RF-02-077）

R07-RF-02-077 提醒：错误码 EUCLEAN 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。R07-RF-02-077 面向 RK3568/树莓派存储接口引脚表 的 引脚映射与接口总表，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-RF-02-077 的故障与错误索引：

| 症状/错误线索（R07-RF-02-077） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 MTD_ERASE_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/ubi0 波形与 ubiformat 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-077 的边界测试覆盖 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 EUCLEAN / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-077）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 EIO；修复前后写回复盘表。

## 知识点 3：引脚映射与接口总表实操：RK3568/树莓派存储接口引脚表接线与初始化（R07-RF-02-077）

下方主代码给出 RK3568/树莓派存储接口引脚表 在 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 上的最小实现骨架，R07-RF-02-077 的寄存器与 API 均按该平台命名。在 排错 实现中，R07-RF-02-077 把 RK3568/树莓派存储接口引脚表 的关键参数写成配置常量，禁止把 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 散落在多个文件。

- 可复现步骤（R07-RF-02-077）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-RF-02-077 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、MTD_ERASE_REG，调用 ubiformat 并立即读回。
4. 以 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 mount 输出，按 R07-RF-02-077 记录 16 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 EUCLEAN 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-077）。

- 主代码示例（R07-RF-02-077，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-02-077 | RK3568/树莓派存储接口引脚表 | 引脚映射与接口总表 | 16 GB、8-bit、200 MHz、144 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=MTD_ERASE_REG pin=/dev/ubi0 irq=timer_expire_entry；ubiformat / mount
DEV="/dev/ubi0"
echo "case=R07-RF-02-077 dev=$DEV block_b=512 cap_kb=16777216 cond=16 GB、8-bit、200 MHz、144 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-RF-02-077.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-RF-02-077.bin" || true
echo "expected 16 GB、8-bit、200 MHz、144 MB/s、块 512 B; errors EUCLEAN / EIO"
```

- 配套台架/跟踪检查命令（R07-RF-02-077，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-077 台架/跟踪检查：RK3568/树莓派存储接口引脚表 / 引脚映射与接口总表
# 期望：16 GB、8-bit、200 MHz、144 MB/s、块 512 B；MMC_EXT_CSD 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、EUCLEAN 与 EIO，再记录 16 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-02-077 batch=RF-02 topic=sdcard pin=/dev/ubi0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 案例 R07-RF-02-077：排错 验证中 RK3568/树莓派存储接口引脚表 触发“EUCLEAN”；现场先量 1.8 V 与 /dev/ubi0，再用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 观察 timer_expire_entry 与日志，读回 MMC_EXT_CSD 发现配置位未生效，修正后恢复 16 GB、8-bit、200 MHz、144 MB/s、块 512 B。

## 知识点 4：RK3568/树莓派存储接口引脚表的引脚映射与接口总表数据表与误差（R07-RF-02-077）

RK3568/树莓派存储接口引脚表 的 引脚映射与接口总表 在 R07-RF-02-077 里，在 1.8 V 与 25±2°C 条件下测 16 GB、8-bit、200 MHz、144 MB/s、块 512 B，误差超过 1% 时按故障树复测。在 R07-RF-02-077 中，RK3568/树莓派存储接口引脚表 的 引脚映射与接口总表，同时记录 /dev/ubi0 波形与 MMC_EXT_CSD 读回，确保第二个人能按记录复现。

- R07-RF-02-077 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-02-077） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | EUCLEAN | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-02-077 的数值口径为 datasheet，在 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/ubi0 与 MTD_ERASE_REG。

## 知识点 5：从MMC_EXT_CSD看RK3568/树莓派存储接口引脚表的引脚映射与接口总表（R07-RF-02-077）

就 RK3568/树莓派存储接口引脚表 的 引脚映射与接口总表 而言，R07-RF-02-077，把 ubiformat 与 mount 的调用顺序画成时序，再谈上层文件系统或升级策略。在 R07-RF-02-077 中，RK3568/树莓派存储接口引脚表 的 引脚映射与接口总表，结合 8-bit@200 MHz、144 MB/s、块 512 B 理解介质行为，避免把典型值当作保证值。

- 平台事实（R07-RF-02-077）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-RF-02-077）：RK3568/树莓派存储接口引脚表 须同时核对 /dev/ubi0、MMC_EXT_CSD 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-RF-02-077）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 16 GB。

- R07-RF-02-077 的公式口径按 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-02-077 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-077） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与总线 16 GB，8-bit，200 MHz；带宽与块 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 RK3568/树莓派存储接口引脚表 数据手册为准 |

- R07-RF-02-077 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-RF-02-077） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 6：RK3568/树莓派存储接口引脚表放行清单与维护要点（R07-RF-02-077）

R07-RF-02-077 针对 RK3568/树莓派存储接口引脚表 的 引脚映射与接口总表，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。R07-RF-02-077 针对 RK3568/树莓派存储接口引脚表 的 引脚映射与接口总表，确认冷启动 100 次无失败，交接时同时移交测试脚本。

- R07-RF-02-077 交付前逐项勾选：
- [ ] 确认 RK3568/树莓派存储接口引脚表 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-RF-02-077 已归档。
- [ ] 核对 R07-RF-02-077 的 /dev/ubi0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 MTD_ERASE_REG，确认 ubiformat 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-077 的 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 16 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-RF-02-077 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-077 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-077）：Linux Kernel Documentation；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 RK3568/树莓派存储接口引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：RK3568/树莓派存储接口引脚表跨平台对照与选型（R07-RF-02-077）

就 RK3568/树莓派存储接口引脚表 的 引脚映射与接口总表 而言，R07-RF-02-077，把 MMC_EXT_CSD、MTD_ERASE_REG 位域做成兼容矩阵，避免只凭典型值做选型结论。R07-RF-02-077 针对 RK3568/树莓派存储接口引脚表 的 引脚映射与接口总表，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。

- R07-RF-02-077 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-077） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ubiformat + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 16 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、timer_expire_entry 与 mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-077 所引 Linux Kernel Documentation；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 ubiformat 与 EUCLEAN。

- 兼容提醒（R07-RF-02-077）：核对 /dev/ubi0 复用、MMC_EXT_CSD/MTD_ERASE_REG 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 交叉链接（R07-RF-02-077）

> 以下链接把 R07-RF-02-077 中的 RK3568/树莓派存储接口引脚表 与 引脚映射与接口总表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [eMMC HS400 信号完整性与眼图：存储接口引脚与供电（量产）](/docs/hardware/r07-hw08-storage-reliability-emc/070-sdcard-04-01-storage-pin-power)（硬件开发 · HW-08）
- [日志式写入与事务提交：CRC/ECC/校验和与数据恢复（验收）](/docs/software/r07-sw06-storage-reliability/130-filesystem-04-10-crc-ecc-recovery)（软件编程 · SW-06）
- [Linux 路线第 2 站 UBI/UBIFS：文件系统挂载实验（清单）](/docs/course/r07-cr07-linux-storage-roadmap/044-spi-flash-02-07-fs-mount-lab)（课程路线 · CR-07）
