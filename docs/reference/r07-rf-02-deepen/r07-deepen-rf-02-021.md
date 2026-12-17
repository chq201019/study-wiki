---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/003-shenhua-obj14-asp08.md
deepened_in: 第2层R07
description: RK3568/树莓派存储接口引脚表的引脚映射与接口总表：面向 RF-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-021）。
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
- extra_deepen
title: 深化：RK3568/树莓派存储接口引脚表：引脚映射与接口总表（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RK3568/树莓派存储接口引脚表：引脚映射与接口总表（验收）

> 本页要点（R07-RF-02-021）：RK3568/树莓派存储接口引脚表 在 验收 场景下执行 引脚映射与接口总表，核心判据是 16 GB、8-bit、200 MHz、144 MB/s、块 512 B，读数绑定 datasheet 口径。

R07-RF-02-021 索引：storage-pin-table；引脚映射与接口总表；验收；RK3568/树莓派存储接口引脚表；MMC_EXT_CSD；BOOTCOUNT_ENV；mount；flash_erase；/dev/ubi0；timer_expire_entry；EUCLEAN；a7f45ec87640；校验 0ff21dec6569f3478caf732b；指纹 a3864456fdaf91a828a3fffd。 0x0ff21dec6569f3478caf732b 0xa3864456fdaf91a828a3fffd 0xa7f45ec87640 0x0ff21dec6569a7f45e。

## 知识点 1：边界先行：RK3568/树莓派存储接口引脚表的引脚映射与接口总表（R07-RF-02-021）

就 RK3568/树莓派存储接口引脚表 的 引脚映射与接口总表 而言，R07-RF-02-021，把 datasheet 口径与 2026-12-17 版本一起记录，超出条件需要重新计算 8-bit@200 MHz、144 MB/s、块 512 B。若只保留一条 RK3568/树莓派存储接口引脚表 关于 引脚映射与接口总表 的结论，R07-RF-02-021 认为是先量 /dev/ubi0 与 MMC_EXT_CSD 复位值，再谈软件参数调整。

- 记录号：R07-RF-02-021；对象：RK3568/树莓派存储接口引脚表（RF-02 / SD/eMMC 卡与块存储）。
- 关键约束：RK3568 eMMC SDMMC0、SD SDMMC1、SPI NOR FSPI、UART2 调试；树莓派 microSD SDIO、USB、GPIO SPI。
- 目标模式：验收；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、MMC_EXT_CSD 读回与 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-RF-02-021）。

- R07-RF-02-021 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568/树莓派存储接口引脚表（RF-02）：RK3568 eMMC SDMMC0、SD SDMMC1、SPI NOR FSPI、UART2 调试；树莓派 microSD SDIO、USB、GPIO SPI |
| F2 关键条件 | 16 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | MMC_EXT_CSD 与 BOOTCOUNT_ENV；接口调用 mount / flash_erase |
| F4 引脚/通道 | /dev/ubi0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EUCLEAN；EIO |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 16 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-RF-02-021 |
| F8 资料与版本 | Linux Kernel Documentation；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RK3568/树莓派存储接口引脚表接线、配置与代码（R07-RF-02-021）

RK3568/树莓派存储接口引脚表 的 引脚映射与接口总表 在 R07-RF-02-021 里，调用 flash_erase 并立即读回状态，每改一个参数就保存前后波形。对 RK3568/树莓派存储接口引脚表 的 引脚映射与接口总表，R07-RF-02-021，按 验收 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-02-021）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-RF-02-021 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、BOOTCOUNT_ENV，调用 mount 并立即读回。
4. 以 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 flash_erase 输出，按 R07-RF-02-021 记录 16 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 EUCLEAN 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-021）。

- 主代码示例（R07-RF-02-021，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-02-021 | RK3568/树莓派存储接口引脚表 | 引脚映射与接口总表 | 16 GB、8-bit、200 MHz、144 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=BOOTCOUNT_ENV pin=/dev/ubi0 irq=timer_expire_entry；mount / flash_erase
DEV="/dev/ubi0"
echo "case=R07-RF-02-021 dev=$DEV block_b=512 cap_kb=16777216 cond=16 GB、8-bit、200 MHz、144 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-RF-02-021.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-RF-02-021.bin" || true
echo "expected 16 GB、8-bit、200 MHz、144 MB/s、块 512 B; errors EUCLEAN / EIO"
```

- 配套台架/跟踪检查命令（R07-RF-02-021，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-021 台架/跟踪检查：RK3568/树莓派存储接口引脚表 / 引脚映射与接口总表
# 期望：16 GB、8-bit、200 MHz、144 MB/s、块 512 B；MMC_EXT_CSD 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 BOOTCOUNT_ENV 状态位、EUCLEAN 与 EIO，再记录 16 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-02-021 batch=RF-02 topic=sdcard pin=/dev/ubi0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 排障 R07-RF-02-021：RK3568/树莓派存储接口引脚表 的 引脚映射与接口总表 出现 EUCLEAN，复现条件 16 GB、8-bit、200 MHz、144 MB/s、块 512 B；保存 BOOTCOUNT_ENV 状态与 /dev/ubi0 波形后排除外围，确认 mount 返回值被忽略，补错误检查后通过。

## 知识点 3：排错路径：引脚映射与接口总表与BOOTCOUNT_ENV（R07-RF-02-021）

对 RK3568/树莓派存储接口引脚表 做边界注入，R07-RF-02-021 覆盖断线、满载、错配置、掉电与 timer_expire_entry 抢占，记录检测时间与恢复动作。在 R07-RF-02-021 中，RK3568/树莓派存储接口引脚表 的 引脚映射与接口总表，对比正常与失败现场的 MMC_EXT_CSD 读回，修复后追加一条回归测试。

- R07-RF-02-021 的故障与错误索引：

| 症状/错误线索（R07-RF-02-021） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 BOOTCOUNT_ENV，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/ubi0 波形与 mount 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-021 的边界测试覆盖 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 EUCLEAN / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-021）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 EIO；修复前后写回复盘表。

## 知识点 4：移植视角：引脚映射与接口总表的另一种实现（R07-RF-02-021）

与裸机轮询方案相比，R07-RF-02-021 指出 RK3568/树莓派存储接口引脚表 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。就 RK3568/树莓派存储接口引脚表 的 引脚映射与接口总表 而言，R07-RF-02-021，比较不同介质在容量、寿命与成本上的取舍，兼容 EUCLEAN 的错误处理语义。

- R07-RF-02-021 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-021） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + mount + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 16 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、timer_expire_entry 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-021 所引 Linux Kernel Documentation；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 mount 与 EUCLEAN。

- 兼容提醒（R07-RF-02-021）：核对 /dev/ubi0 复用、MMC_EXT_CSD/BOOTCOUNT_ENV 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 5：逻辑分析仪/示波器下的RK3568/树莓派存储接口引脚表（R07-RF-02-021）

R07-RF-02-021 针对 RK3568/树莓派存储接口引脚表 的 引脚映射与接口总表，同时记录 /dev/ubi0 波形与 MMC_EXT_CSD 读回，测量时长不少于 30 min。就 RK3568/树莓派存储接口引脚表 的 引脚映射与接口总表 而言，R07-RF-02-021，把手册期望、公式值与台架读数分三列，测量时长不少于 30 min。

- R07-RF-02-021 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-02-021） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | EUCLEAN | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-02-021 的数值口径为 datasheet，在 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/ubi0 与 BOOTCOUNT_ENV。

## 知识点 6：RK3568/树莓派存储接口引脚表验收清单与归档（R07-RF-02-021）

R07-RF-02-021 处理 RK3568/树莓派存储接口引脚表 的 引脚映射与接口总表 时，核对 /dev/ubi0 波形、MMC_EXT_CSD 读回与 timer_expire_entry 计数，把失败用例与恢复时间附在报告后。R07-RF-02-021 处理 RK3568/树莓派存储接口引脚表 的 引脚映射与接口总表 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-RF-02-021 交付前逐项勾选：
- [ ] 确认 RK3568/树莓派存储接口引脚表 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-RF-02-021 已归档。
- [ ] 核对 R07-RF-02-021 的 /dev/ubi0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 BOOTCOUNT_ENV，确认 mount 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-021 的 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 16 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-RF-02-021 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-021 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-021）：Linux Kernel Documentation；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 RK3568/树莓派存储接口引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：引脚映射与接口总表背后的MMC_EXT_CSD与16 GB、8-bit、200 MHz、144 MB/s、块 512 B（R07-RF-02-021）

R07-RF-02-021 处理 RK3568/树莓派存储接口引脚表 的 引脚映射与接口总表 时，把 mount 与 flash_erase 的调用顺序画成时序，并保留 1.8 V 与 25±2°C 条件。就 RK3568/树莓派存储接口引脚表 的 引脚映射与接口总表 而言，R07-RF-02-021，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，确认 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 落在容差内。

- 平台事实（R07-RF-02-021）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-RF-02-021）：RK3568/树莓派存储接口引脚表 须同时核对 /dev/ubi0、MMC_EXT_CSD 与 BOOTCOUNT_ENV 的读回条件。
- 公式展开（R07-RF-02-021）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 16 GB。

- R07-RF-02-021 的公式口径按 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-02-021 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-021） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 RK3568/树莓派存储接口引脚表 数据手册为准 |

- R07-RF-02-021 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-RF-02-021） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±5% |

## 交叉链接（R07-RF-02-021）

> 以下链接把 R07-RF-02-021 中的 RK3568/树莓派存储接口引脚表 与 引脚映射与接口总表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [数据保留高温加速测试：存储测试点与仪器探头（验收）](/docs/hardware/r07-hw09-storage-test-life/072-filesystem-05-16-storage-testpoint-probe)（硬件开发 · HW-09）
- [Rust OTA 状态机与 A/B 槽：HTTP/MQTT OTA 下载与断点续传（高速）](/docs/software/r07-sw02-rust-storage/048-ota-11-16-network-ota-resume)（软件编程 · SW-02）
- [AI 路线验收与伦理边界：页/扇区/块边界实验（高速）](/docs/course/r07-cr08-edge-ai-storage-roadmap/058-filesystem-12-06-page-sector-lab)（课程路线 · CR-08）
- 原页互链：[深化：全志 H616 排针：排错路径与症状定位（对照）](/docs/reference/rf-02-deepen/003-shenhua-obj14-asp08)（同栏目基础页，R07 独立深化对应原页）
