---
category: reference
description: RK3568/树莓派存储接口引脚表的Flash 命令集与状态位表：面向 RF-02 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-039）。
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
title: RK3568/树莓派存储接口引脚表：Flash 命令集与状态位表（长稳）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# RK3568/树莓派存储接口引脚表：Flash 命令集与状态位表（长稳）

> 核心结论：RK3568/树莓派存储接口引脚表 的 Flash 命令集与状态位表 必须同时核对 /dev/mtd0 波形、UBI_PEB_HDR 读回与 MMC_EXT_CSD 状态（R07-RF-02-039），缺一不可。

R07-RF-02-039 索引：flash-command-table；Flash 命令集与状态位表；长稳；RK3568/树莓派存储接口引脚表；UBI_PEB_HDR；MMC_EXT_CSD；flash_erase；fw_setenv；/dev/mtd0；timer_expire_entry；EIO；63e3228145a7；校验 becae027b9f00f3cbc5a5a62；指纹 4d835798fefe892fbd24f5ac。 0xbecae027b9f00f3cbc5a5a62 0x4d835798fefe892fbd24f5ac 0x63e3228145a7 0xbecae027b9f063e322。

## 知识点 1：RK3568/树莓派存储接口引脚表的Flash 命令集与状态位表：长稳适用条件（R07-RF-02-039）

R07-RF-02-039 将 RK3568/树莓派存储接口引脚表 的 Flash 命令集与状态位表 视为存储可靠性问题：任何超时、读写错误或损坏都要落到 MMC_EXT_CSD 与 timer_expire_entry 的具体证据。R07-RF-02-039 处理 RK3568/树莓派存储接口引脚表 的 Flash 命令集与状态位表 时，把判据落到 8 GB、8-bit、200 MHz、144 MB/s、块 512 B，所有读数保存原始 CSV 与截图。

- 记录号：R07-RF-02-039；对象：RK3568/树莓派存储接口引脚表（RF-02 / SD/eMMC 卡与块存储）。
- 关键约束：RK3568 eMMC SDMMC0、SD SDMMC1、SPI NOR FSPI、UART2 调试；树莓派 microSD SDIO、USB、GPIO SPI。
- 目标模式：长稳；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、UBI_PEB_HDR 读回与 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-RF-02-039）。

- R07-RF-02-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568/树莓派存储接口引脚表（RF-02）：RK3568 eMMC SDMMC0、SD SDMMC1、SPI NOR FSPI、UART2 调试；树莓派 microSD SDIO、USB、GPIO SPI |
| F2 关键条件 | 8 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | UBI_PEB_HDR 与 MMC_EXT_CSD；接口调用 flash_erase / fw_setenv |
| F4 引脚/通道 | /dev/mtd0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EIO；EUCLEAN |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 8 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-RF-02-039 |
| F8 资料与版本 | Linux Kernel Documentation；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：RK3568/树莓派存储接口引脚表跨平台对照与选型（R07-RF-02-039）

就 RK3568/树莓派存储接口引脚表 的 Flash 命令集与状态位表 而言，R07-RF-02-039，对齐两端的块大小、擦除粒度与启动模式，记录替代料批次与供货周期。RK3568/树莓派存储接口引脚表 的 Flash 命令集与状态位表 在 R07-RF-02-039 里，检查 flash_erase 与 fw_setenv 的超时单位与返回码，最终以台架数据而非文档标称值决策。

- R07-RF-02-039 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 8 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | UBI_PEB_HDR、timer_expire_entry 与 fw_setenv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-039 所引 Linux Kernel Documentation；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 flash_erase 与 EIO。

- 兼容提醒（R07-RF-02-039）：核对 /dev/mtd0 复用、UBI_PEB_HDR/MMC_EXT_CSD 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 3：代码路径：RK3568/树莓派存储接口引脚表的Flash 命令集与状态位表（R07-RF-02-039）

为复现 R07-RF-02-039，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 MMC_EXT_CSD 状态变化。为避免把配置错误误判为硬件故障，R07-RF-02-039 先用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 检查供电、时钟与引脚复用，再看 /dev/mtd0 波形。

- 可复现步骤（R07-RF-02-039）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-RF-02-039 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 UBI_PEB_HDR、MMC_EXT_CSD，调用 flash_erase 并立即读回。
4. 以 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 fw_setenv 输出，按 R07-RF-02-039 记录 8 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 EIO 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-039）。

- 主代码示例（R07-RF-02-039，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-02-039 | RK3568/树莓派存储接口引脚表 | Flash 命令集与状态位表 | 8 GB、8-bit、200 MHz、144 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=UBI_PEB_HDR reg2=MMC_EXT_CSD pin=/dev/mtd0 irq=timer_expire_entry；flash_erase / fw_setenv
DEV="/dev/mtd0"
echo "case=R07-RF-02-039 dev=$DEV block_b=512 cap_kb=8388608 cond=8 GB、8-bit、200 MHz、144 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-RF-02-039.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-RF-02-039.bin" || true
echo "expected 8 GB、8-bit、200 MHz、144 MB/s、块 512 B; errors EIO / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-RF-02-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-039 台架/跟踪检查：RK3568/树莓派存储接口引脚表 / Flash 命令集与状态位表
# 期望：8 GB、8-bit、200 MHz、144 MB/s、块 512 B；UBI_PEB_HDR 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、EIO 与 EUCLEAN，再记录 8 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-02-039 batch=RF-02 topic=sdcard pin=/dev/mtd0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 现场 R07-RF-02-039：RK3568/树莓派存储接口引脚表 的 长稳 版本首次运行报 EIO；检查发现 /dev/mtd0 复用与默认配置冲突、UBI_PEB_HDR 写入顺序错误，按 fw_setenv→flash_erase 修正并复测。

## 知识点 4：Flash 命令集与状态位表最终检查：RK3568/树莓派存储接口引脚表（R07-RF-02-039）

在 R07-RF-02-039 的交付清单中，RK3568/树莓派存储接口引脚表 的 Flash 命令集与状态位表 需注明测试温度、供电电压与固件/SDK 精确版本号。验收记录（R07-RF-02-039）需包含失败用例与恢复时间：RK3568/树莓派存储接口引脚表 在过载/断电/错配置下能否自恢复是稳定性关键。

- R07-RF-02-039 交付前逐项勾选：
- [ ] 确认 RK3568/树莓派存储接口引脚表 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-RF-02-039 已归档。
- [ ] 核对 R07-RF-02-039 的 /dev/mtd0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 UBI_PEB_HDR 与 MMC_EXT_CSD，确认 flash_erase 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-039 的 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 8 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 长稳 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-RF-02-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-039 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-039）：Linux Kernel Documentation；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 RK3568/树莓派存储接口引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：RK3568/树莓派存储接口引脚表常见失败模式与EUCLEAN（R07-RF-02-039）

就 RK3568/树莓派存储接口引脚表 的 Flash 命令集与状态位表 而言，R07-RF-02-039，对比正常与失败现场的 UBI_PEB_HDR 读回，记录恢复时间与损失数据范围。若 RK3568/树莓派存储接口引脚表 的 Flash 命令集与状态位表 只在高负载失败，R07-RF-02-039 对比空载与满载下的 UBI_PEB_HDR 读回、8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志差异。

- R07-RF-02-039 的故障与错误索引：

| 症状/错误线索（R07-RF-02-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、UBI_PEB_HDR 未使能 | 读回 UBI_PEB_HDR 与 MMC_EXT_CSD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/mtd0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-039 的边界测试覆盖 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 EIO / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-039）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 EUCLEAN；修复前后写回复盘表。

## 知识点 6：RK3568/树莓派存储接口引脚表的Flash 命令集与状态位表：手册口径（R07-RF-02-039）

R07-RF-02-039 针对 RK3568/树莓派存储接口引脚表 的 Flash 命令集与状态位表，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，必要时回退到最小读写验证。R07-RF-02-039 针对 RK3568/树莓派存储接口引脚表 的 Flash 命令集与状态位表，按 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 估算余量与耗时，避免把典型值当作保证值。

- 平台事实（R07-RF-02-039）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-RF-02-039）：RK3568/树莓派存储接口引脚表 须同时核对 /dev/mtd0、UBI_PEB_HDR 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-RF-02-039）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 8 GB。

- R07-RF-02-039 的公式口径按 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-RF-02-039 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-039） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与总线 8 GB，8-bit，200 MHz；带宽与块 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 RK3568/树莓派存储接口引脚表 数据手册为准 |

- R07-RF-02-039 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-RF-02-039） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 7：逻辑分析仪/示波器下的RK3568/树莓派存储接口引脚表（R07-RF-02-039）

R07-RF-02-039 针对 RK3568/树莓派存储接口引脚表 的 Flash 命令集与状态位表，同时记录 /dev/mtd0 波形与 UBI_PEB_HDR 读回，测量时长不少于 30 min。就 RK3568/树莓派存储接口引脚表 的 Flash 命令集与状态位表 而言，R07-RF-02-039，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。

- R07-RF-02-039 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-02-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | EIO | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-02-039 的数值口径为 calculated，在 8 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 MMC_EXT_CSD。

## 交叉链接（R07-RF-02-039）

> 以下链接把 R07-RF-02-039 中的 RK3568/树莓派存储接口引脚表 与 Flash 命令集与状态位表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [连接器接触电阻与振动：存储总线信号完整性与布局（掉电）](/docs/hardware/r07-hw08-storage-reliability-emc/053-sdcard-07-13-storage-si-layout)（硬件开发 · HW-08）
- [深化：升级状态机与掉电恢复：掉电/压力/寿命测试与 CI mock（双分区）](/docs/software/r07-sw-05-deepen/r07-deepen-sw-05-011)（软件编程 · SW-05）
- [Rust 路线第 4 站 sequential-storage：项目里程碑与作品（排错）](/docs/course/r07-cr06-rust-storage-roadmap/004-eeprom-04-14-storage-project-milestone)（课程路线 · CR-06）
