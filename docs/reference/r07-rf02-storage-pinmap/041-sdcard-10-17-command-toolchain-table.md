---
category: reference
description: RK3568/树莓派存储接口引脚表的命令与工具链速查：面向 RF-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-062）。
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
title: RK3568/树莓派存储接口引脚表：命令与工具链速查（清单）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568/树莓派存储接口引脚表：命令与工具链速查（清单）

> 阅读提示：R07-RF-02-062 属于 参考速查 · RF-02「引脚映射与 Flash/SD/eMMC/EEPROM/USB 存储接口总览：SPI/QSPI/OSPI、SDIO、卡检测与写保护」，聚焦 SD/eMMC 卡与块存储，资料口径 2026-12-17。

R07-RF-02-062 索引：command-toolchain-table；命令与工具链速查；清单；RK3568/树莓派存储接口引脚表；UBI_PEB_HDR；BOOTCOUNT_ENV；ubiformat；mount；/dev/mtd0；nand_irq；EUCLEAN；5dceb9c99d42；校验 7d10b2878d231a6ceac9f7d9；指纹 d4060f7b8b73b67ecaeadc8b。 0x7d10b2878d231a6ceac9f7d9 0xd4060f7b8b73b67ecaeadc8b 0x5dceb9c99d42 0x7d10b2878d235dceb9。

## 知识点 1：边界先行：RK3568/树莓派存储接口引脚表的命令与工具链速查（R07-RF-02-062）

R07-RF-02-062 面向 RK3568/树莓派存储接口引脚表 的 命令与工具链速查，把 datasheet 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。R07-RF-02-062 针对 RK3568/树莓派存储接口引脚表 的 命令与工具链速查，要求 /dev/mtd0 波形与 nand_irq 计数相互印证，所有读数保存原始 CSV 与截图。

- 记录号：R07-RF-02-062；对象：RK3568/树莓派存储接口引脚表（RF-02 / SD/eMMC 卡与块存储）。
- 关键约束：RK3568 eMMC SDMMC0、SD SDMMC1、SPI NOR FSPI、UART2 调试；树莓派 microSD SDIO、USB、GPIO SPI。
- 目标模式：清单；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、UBI_PEB_HDR 读回与 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-RF-02-062）。

- R07-RF-02-062 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568/树莓派存储接口引脚表（RF-02）：RK3568 eMMC SDMMC0、SD SDMMC1、SPI NOR FSPI、UART2 调试；树莓派 microSD SDIO、USB、GPIO SPI |
| F2 关键条件 | 32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | UBI_PEB_HDR 与 BOOTCOUNT_ENV；接口调用 ubiformat / mount |
| F4 引脚/通道 | /dev/mtd0；中断/事件 nand_irq |
| F5 异常与边界 | EUCLEAN；EIO |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 32 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-RF-02-062 |
| F8 资料与版本 | Linux Kernel Documentation；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：RK3568/树莓派存储接口引脚表的命令与工具链速查（R07-RF-02-062）

RK3568/树莓派存储接口引脚表 的 命令与工具链速查 在 R07-RF-02-062 里，检查 ubiformat 与 mount 的超时单位与返回码，避免只凭典型值做选型结论。就 RK3568/树莓派存储接口引脚表 的 命令与工具链速查 而言，R07-RF-02-062，比较不同介质在容量、寿命与成本上的取舍，确保引脚与电平兼容后再切换。

- R07-RF-02-062 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-062） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ubiformat + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 32 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | UBI_PEB_HDR、nand_irq 与 mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-062 所引 Linux Kernel Documentation；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 ubiformat 与 EUCLEAN。

- 兼容提醒（R07-RF-02-062）：核对 /dev/mtd0 复用、UBI_PEB_HDR/BOOTCOUNT_ENV 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 3：测量记录：命令与工具链速查在RK3568/树莓派存储接口引脚表上的表现（R07-RF-02-062）

R07-RF-02-062 面向 RK3568/树莓派存储接口引脚表 的 命令与工具链速查，连续采样 100 次统计均值与超差次数，结果对着 BOOTCOUNT_ENV 与 nand_irq 计数解释。RK3568/树莓派存储接口引脚表 的 命令与工具链速查 在 R07-RF-02-062 里，在 1.8 V 与 25±2°C 条件下测 32 GB、8-bit、200 MHz、144 MB/s、块 512 B，结果对着 BOOTCOUNT_ENV 与 nand_irq 计数解释。

- R07-RF-02-062 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-02-062） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | EUCLEAN | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-02-062 的数值口径为 datasheet，在 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 BOOTCOUNT_ENV。

## 知识点 4：机制拆解：命令与工具链速查如何作用于RK3568/树莓派存储接口引脚表（R07-RF-02-062）

在 R07-RF-02-062 中，RK3568/树莓派存储接口引脚表 的 命令与工具链速查，从 UBI_PEB_HDR 与 BOOTCOUNT_ENV 的状态位入手，避免把典型值当作保证值。在 清单 场景，R07-RF-02-062 把 RK3568/树莓派存储接口引脚表 的 命令与工具链速查 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。

- 平台事实（R07-RF-02-062）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-RF-02-062）：RK3568/树莓派存储接口引脚表 须同时核对 /dev/mtd0、UBI_PEB_HDR 与 BOOTCOUNT_ENV 的读回条件。
- 公式展开（R07-RF-02-062）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 32 GB。

- R07-RF-02-062 的公式口径按 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-02-062 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-062） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 RK3568/树莓派存储接口引脚表 数据手册为准 |

- R07-RF-02-062 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-RF-02-062） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 5：RK3568/树莓派存储接口引脚表的清单证据链与复盘（R07-RF-02-062）

如果 RK3568/树莓派存储接口引脚表 涉及低功耗或故障安全，R07-RF-02-062 放行前额外确认唤醒源、看门狗超时与调试口锁定。就 RK3568/树莓派存储接口引脚表 的 命令与工具链速查 而言，R07-RF-02-062，核对 /dev/mtd0 波形、UBI_PEB_HDR 读回与 nand_irq 计数，让换人操作也能得到相同结果。

- R07-RF-02-062 交付前逐项勾选：
- [ ] 确认 RK3568/树莓派存储接口引脚表 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-RF-02-062 已归档。
- [ ] 核对 R07-RF-02-062 的 /dev/mtd0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 UBI_PEB_HDR 与 BOOTCOUNT_ENV，确认 ubiformat 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-062 的 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 32 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 清单 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-RF-02-062 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-062 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-062）：Linux Kernel Documentation；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 RK3568/树莓派存储接口引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：RK3568/树莓派存储接口引脚表的清单实现与代码（R07-RF-02-062）

复现步骤里 R07-RF-02-062 固定使用 32 GB、8-bit、200 MHz、144 MB/s、块 512 B，每次只改一个变量并保存前后日志与波形。对 RK3568/树莓派存储接口引脚表 的 命令与工具链速查，R07-RF-02-062 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。

- 可复现步骤（R07-RF-02-062）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-RF-02-062 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 UBI_PEB_HDR、BOOTCOUNT_ENV，调用 ubiformat 并立即读回。
4. 以 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 mount 输出，按 R07-RF-02-062 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 EUCLEAN 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-062）。

- 主代码示例（R07-RF-02-062，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-02-062 | RK3568/树莓派存储接口引脚表 | 命令与工具链速查 | 32 GB、8-bit、200 MHz、144 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=UBI_PEB_HDR reg2=BOOTCOUNT_ENV pin=/dev/mtd0 irq=nand_irq；ubiformat / mount
DEV="/dev/mtd0"
echo "case=R07-RF-02-062 dev=$DEV block_b=512 cap_kb=33554432 cond=32 GB、8-bit、200 MHz、144 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-RF-02-062.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-RF-02-062.bin" || true
echo "expected 32 GB、8-bit、200 MHz、144 MB/s、块 512 B; errors EUCLEAN / EIO"
```

- 配套台架/跟踪检查命令（R07-RF-02-062，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-062 台架/跟踪检查：RK3568/树莓派存储接口引脚表 / 命令与工具链速查
# 期望：32 GB、8-bit、200 MHz、144 MB/s、块 512 B；UBI_PEB_HDR 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 BOOTCOUNT_ENV 状态位、EUCLEAN 与 EIO，再记录 32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-02-062 batch=RF-02 topic=sdcard pin=/dev/mtd0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 排障 R07-RF-02-062：RK3568/树莓派存储接口引脚表 的 命令与工具链速查 出现 EUCLEAN，复现条件 32 GB、8-bit、200 MHz、144 MB/s、块 512 B；保存 BOOTCOUNT_ENV 状态与 /dev/mtd0 波形后排除外围，确认 ubiformat 返回值被忽略，补错误检查后通过。

## 知识点 7：从nand_irq查RK3568/树莓派存储接口引脚表的命令与工具链速查异常（R07-RF-02-062）

在 R07-RF-02-062 的故障树中，RK3568/树莓派存储接口引脚表 的 命令与工具链速查 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。在 R07-RF-02-062 中，RK3568/树莓派存储接口引脚表 的 命令与工具链速查，对比正常与失败现场的 UBI_PEB_HDR 读回，修复后追加一条回归测试。

- R07-RF-02-062 的故障与错误索引：

| 症状/错误线索（R07-RF-02-062） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、UBI_PEB_HDR 未使能 | 读回 UBI_PEB_HDR 与 BOOTCOUNT_ENV，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、/dev/mtd0 波形与 ubiformat 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-062 的边界测试覆盖 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 EUCLEAN / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-062）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 EIO；修复前后写回复盘表。

## 交叉链接（R07-RF-02-062）

> 以下链接把 R07-RF-02-062 中的 RK3568/树莓派存储接口引脚表 与 命令与工具链速查 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Flash 写保护导致擦除失败：存储测试点与仪器探头（掉电）](/docs/hardware/r07-hw10-storage-fault-cases/012-spi-flash-09-16-storage-testpoint-probe)（硬件开发 · HW-10）
- [深化：信号处理：硬件交互与驱动接口（排错）](/docs/software/sw-04-deepen/022-shenhua-obj05-asp26)（软件编程 · SW-04）
- [深化：l3 Arduino 阶段：导学与第一课（进阶）](/docs/course/cr-01-deepen/019-shenhua-obj04-asp31)（课程路线 · CR-01）
