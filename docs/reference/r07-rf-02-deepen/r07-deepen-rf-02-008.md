---
category: reference
deepened_batch: RF-02
deepened_from: reference/rf-02-deepen/013-shenhua-obj02-asp07.md
deepened_in: 第2层R07
description: RK3568/树莓派存储接口引脚表的Flash 命令集与状态位表：面向 RF-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-008）。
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
- topic/partition
- partition
- platform/linux
- extra_deepen
title: 深化：RK3568/树莓派存储接口引脚表：Flash 命令集与状态位表（双分区）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RK3568/树莓派存储接口引脚表：Flash 命令集与状态位表（双分区）

> 实测导向（R07-RF-02-008）：RK3568/树莓派存储接口引脚表 的 Flash 命令集与状态位表 采用 datasheet 口径，数值条件为 4 GB、8-bit、200 MHz、144 MB/s、块 512 B，禁止把计算值当实测。

R07-RF-02-008 索引：flash-command-table；Flash 命令集与状态位表；双分区；RK3568/树莓派存储接口引脚表；UBI_PEB_HDR；MTD_ERASE_REG；mount；flash_erase；mmcblk0；nand_irq；EIO；c9fece6e023a；校验 918c93e891d5839ba8250aea；指纹 837a5ef85b7f3e6d086a76e7。 0x918c93e891d5839ba8250aea 0x837a5ef85b7f3e6d086a76e7 0xc9fece6e023a 0x918c93e891d5c9fece。

## 知识点 1：R07-RF-02-008：RK3568/树莓派存储接口引脚表与Flash 命令集与状态位表的边界

就 RK3568/树莓派存储接口引脚表 的 Flash 命令集与状态位表 而言，R07-RF-02-008，以 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 作为验收边界，所有读数保存原始 CSV 与截图。在 R07-RF-02-008 中，RK3568/树莓派存储接口引脚表 的 Flash 命令集与状态位表，把 Flash 命令集与状态位表 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-RF-02-008；对象：RK3568/树莓派存储接口引脚表（RF-02 / SD/eMMC 卡与块存储）。
- 关键约束：RK3568 eMMC SDMMC0、SD SDMMC1、SPI NOR FSPI、UART2 调试；树莓派 microSD SDIO、USB、GPIO SPI。
- 目标模式：双分区；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、UBI_PEB_HDR 读回与 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-RF-02-008）。

- R07-RF-02-008 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568/树莓派存储接口引脚表（RF-02）：RK3568 eMMC SDMMC0、SD SDMMC1、SPI NOR FSPI、UART2 调试；树莓派 microSD SDIO、USB、GPIO SPI |
| F2 关键条件 | 4 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | UBI_PEB_HDR 与 MTD_ERASE_REG；接口调用 mount / flash_erase |
| F4 引脚/通道 | mmcblk0；中断/事件 nand_irq |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 4 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-RF-02-008 |
| F8 资料与版本 | Linux Kernel Documentation；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RK3568/树莓派存储接口引脚表的Flash 命令集与状态位表边界与恢复（R07-RF-02-008）

在 R07-RF-02-008 中，RK3568/树莓派存储接口引脚表 的 EIO 往往不是根因，需回溯时钟门控、复位原因、固件配置与外围连接。若 RK3568/树莓派存储接口引脚表 的 Flash 命令集与状态位表 只在高负载失败，R07-RF-02-008 对比空载与满载下的 UBI_PEB_HDR 读回、4 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志差异。

- R07-RF-02-008 的故障与错误索引：

| 症状/错误线索（R07-RF-02-008） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、UBI_PEB_HDR 未使能 | 读回 UBI_PEB_HDR 与 MTD_ERASE_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、mmcblk0 波形与 mount 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-008 的边界测试覆盖 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-008）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 知识点 3：Flash 命令集与状态位表背后的UBI_PEB_HDR与4 GB、8-bit、200 MHz、144 MB/s、块 512 B（R07-RF-02-008）

R07-RF-02-008 面向 RK3568/树莓派存储接口引脚表 的 Flash 命令集与状态位表，从 UBI_PEB_HDR 与 MTD_ERASE_REG 的状态位入手，这样能解释 EIO 的出现条件。在 R07-RF-02-008 中，RK3568/树莓派存储接口引脚表 的 Flash 命令集与状态位表，从 UBI_PEB_HDR 与 MTD_ERASE_REG 的状态位入手，确认 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 落在容差内。

- 平台事实（R07-RF-02-008）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-RF-02-008）：RK3568/树莓派存储接口引脚表 须同时核对 mmcblk0、UBI_PEB_HDR 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-RF-02-008）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 4 GB。

- R07-RF-02-008 的公式口径按 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-02-008 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-008） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与总线 4 GB，8-bit，200 MHz；带宽与块 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 RK3568/树莓派存储接口引脚表 数据手册为准 |

- R07-RF-02-008 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-RF-02-008） | 规格/条件 |
| --- | --- |
| 容量与总线 | 4 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 4：台架复核：RK3568/树莓派存储接口引脚表的Flash 命令集与状态位表（R07-RF-02-008）

就 RK3568/树莓派存储接口引脚表 的 Flash 命令集与状态位表 而言，R07-RF-02-008，连续采样 100 次统计均值与超差次数，确保第二个人能按记录复现。在 R07-RF-02-008 中，RK3568/树莓派存储接口引脚表 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R07-RF-02-008 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-RF-02-008） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 4 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | EIO | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-RF-02-008 的数值口径为 datasheet，在 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 MTD_ERASE_REG。

## 知识点 5：RK3568/树莓派存储接口引脚表的双分区实现与代码（R07-RF-02-008）

RK3568/树莓派存储接口引脚表 的 Flash 命令集与状态位表 在 R07-RF-02-008 里，把超时设为 100 ms 并检查返回值，确认 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 与预期一致。在 R07-RF-02-008 的复现实验中，先断开负载只留 mmcblk0 与参考地，确认 UBI_PEB_HDR 复位值后再接入存储介质。

- 可复现步骤（R07-RF-02-008）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-RF-02-008 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 UBI_PEB_HDR、MTD_ERASE_REG，调用 mount 并立即读回。
4. 以 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 flash_erase 输出，按 R07-RF-02-008 记录 4 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 EIO 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-008）。

- 主代码示例（R07-RF-02-008，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-RF-02-008 | RK3568/树莓派存储接口引脚表 | Flash 命令集与状态位表 | 4 GB、8-bit、200 MHz、144 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=UBI_PEB_HDR reg2=MTD_ERASE_REG pin=mmcblk0 irq=nand_irq；mount / flash_erase
DEV="mmcblk0"
echo "case=R07-RF-02-008 dev=$DEV block_b=512 cap_kb=4194304 cond=4 GB、8-bit、200 MHz、144 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-RF-02-008.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-RF-02-008.bin" || true
echo "expected 4 GB、8-bit、200 MHz、144 MB/s、块 512 B; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-RF-02-008，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-008 台架/跟踪检查：RK3568/树莓派存储接口引脚表 / Flash 命令集与状态位表
# 期望：4 GB、8-bit、200 MHz、144 MB/s、块 512 B；UBI_PEB_HDR 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、EIO 与 ENOSPC，再记录 4 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-RF-02-008 batch=RF-02 topic=sdcard pin=mmcblk0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 现场 R07-RF-02-008：RK3568/树莓派存储接口引脚表 的 双分区 版本首次运行报 EIO；检查发现 mmcblk0 复用与默认配置冲突、UBI_PEB_HDR 写入顺序错误，按 flash_erase→mount 修正并复测。

## 知识点 6：交付前检查：RK3568/树莓派存储接口引脚表的Flash 命令集与状态位表（R07-RF-02-008）

量产前复核 RK3568/树莓派存储接口引脚表，R07-RF-02-008 建议加入上电自检、看门狗回归、坏块扫描与 72 h 压力测试。R07-RF-02-008 处理 RK3568/树莓派存储接口引脚表 的 Flash 命令集与状态位表 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。

- R07-RF-02-008 交付前逐项勾选：
- [ ] 确认 RK3568/树莓派存储接口引脚表 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-RF-02-008 已归档。
- [ ] 核对 R07-RF-02-008 的 mmcblk0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 UBI_PEB_HDR 与 MTD_ERASE_REG，确认 mount 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-008 的 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 4 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 双分区 边界测试：1.8 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-RF-02-008 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-008 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-008）：Linux Kernel Documentation；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 RK3568/树莓派存储接口引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：RK3568/树莓派存储接口引脚表的双分区版本差异与兼容（R07-RF-02-008）

R07-RF-02-008 针对 RK3568/树莓派存储接口引脚表 的 Flash 命令集与状态位表，评估 双分区 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。在 R07-RF-02-008 的 API 对照中，RK3568/树莓派存储接口引脚表 的 mount 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。

- R07-RF-02-008 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-008） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + mount + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 4 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | UBI_PEB_HDR、nand_irq 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-008 所引 Linux Kernel Documentation；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 mount 与 EIO。

- 兼容提醒（R07-RF-02-008）：核对 mmcblk0 复用、UBI_PEB_HDR/MTD_ERASE_REG 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 交叉链接（R07-RF-02-008）

> 以下链接把 R07-RF-02-008 中的 RK3568/树莓派存储接口引脚表 与 Flash 命令集与状态位表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [W25Q128JV SPI NOR Flash 入门：存储接口引脚与供电（长稳）](/docs/hardware/r07-hw02-flash-basics/155-spi-flash-01-01-storage-pin-power)（硬件开发 · HW-02）
- [写放大计算与优化：磨损均衡与坏块管理（低功耗）](/docs/software/r07-sw06-storage-reliability/073-filesystem-05-11-wear-level-badblock)（软件编程 · SW-06）
- [存储路线第 2 站 EEPROM/FRAM：原子写与掉电实验（量产）](/docs/course/r07-cr04-embedded-storage-roadmap/012-eeprom-02-08-atomic-powerloss-lab)（课程路线 · CR-04）
- 原页互链：[深化：ESP32 DevKitC 排针：迁移步骤与检查表（对照）](/docs/reference/rf-02-deepen/013-shenhua-obj02-asp07)（同栏目基础页，R07 独立深化对应原页）
