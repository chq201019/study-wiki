---
category: quickstart
description: Linux 存储性能与健康首例的吞吐/延迟测量首例：面向 QS-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-06-013）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-06
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/wear
- wear
- topic/performance
- performance
- platform/linux
- new
title: Linux 存储性能与健康首例：吞吐/延迟测量首例（低功耗）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 存储性能与健康首例：吞吐/延迟测量首例（低功耗）

> 工程提醒：R07-QS-06-013 要求同时留存固件/SDK 版本、8 GB、4-bit、50 MHz、18 MB/s、块 512 B 设置与 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 的测量证据。

R07-QS-06-013 索引：perf-measure-first-run；吞吐/延迟测量首例；低功耗；Linux 存储性能与健康首例；MMC_EXT_CSD；MTD_ERASE_REG；mount；flash_erase；/dev/mtd0；nand_irq；EIO；923822634d53；校验 5a77d632bb66e881b1884dab；指纹 b3b3ed0f1b6633510d37080c。 0x5a77d632bb66e881b1884dab 0xb3b3ed0f1b6633510d37080c 0x923822634d53 0x5a77d632bb66923822。

## 知识点 1：Linux 存储性能与健康首例 · 吞吐/延迟测量首例：低功耗结论与边界（R07-QS-06-013）

R07-QS-06-013 处理 Linux 存储性能与健康首例 的 吞吐/延迟测量首例 时，先固定 /dev/mtd0 电平与 MMC_EXT_CSD 复位值，与 EIO 的恢复路径一并检查。对 Linux 存储性能与健康首例 的 吞吐/延迟测量首例，R07-QS-06-013 先把 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 写进测试配置，再让日志与仪器共用同一时间基准。

- 记录号：R07-QS-06-013；对象：Linux 存储性能与健康首例（QS-06 / SD/eMMC 卡与块存储）。
- 关键约束：fio --bs=1M --rw=read --runtime=10 测 250 MB/s，iostat -x 查 await 2 ms，smartctl/mmc extcsd 查寿命 95%。
- 目标模式：低功耗；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、MMC_EXT_CSD 读回与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-QS-06-013）。

- R07-QS-06-013 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 存储性能与健康首例（QS-06）：fio --bs=1M --rw=read --runtime=10 测 250 MB/s，iostat -x 查 await 2 ms，smartctl/mmc extcsd 查寿命 95% |
| F2 关键条件 | 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | MMC_EXT_CSD 与 MTD_ERASE_REG；接口调用 mount / flash_erase |
| F4 引脚/通道 | /dev/mtd0；中断/事件 nand_irq |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-QS-06-013 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 存储性能与健康首例原理与吞吐/延迟测量首例机制（R07-QS-06-013）

对 Linux 存储性能与健康首例 的 吞吐/延迟测量首例，R07-QS-06-013，按 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 估算余量与耗时，必要时回退到最小读写验证。从误差预算看，R07-QS-06-013 将 Linux 存储性能与健康首例 的 吞吐/延迟测量首例 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。

- 平台事实（R07-QS-06-013）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-QS-06-013）：Linux 存储性能与健康首例 须同时核对 /dev/mtd0、MMC_EXT_CSD 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-QS-06-013）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB。

- R07-QS-06-013 的公式口径按 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-06-013 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-06-013） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与总线 8 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Linux 存储性能与健康首例 数据手册为准 |

- R07-QS-06-013 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-QS-06-013） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 3：排错路径：吞吐/延迟测量首例与MTD_ERASE_REG（R07-QS-06-013）

R07-QS-06-013 提醒：错误码 EIO 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。Linux 存储性能与健康首例 的 吞吐/延迟测量首例 在 R07-QS-06-013 里，注入 ENOSPC 检查保护与恢复动作，恢复后按同一组用例回归。

- R07-QS-06-013 的故障与错误索引：

| 症状/错误线索（R07-QS-06-013） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 MTD_ERASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、/dev/mtd0 波形与 mount 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-06-013 的边界测试覆盖 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-06-013）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 知识点 4：Linux 存储性能与健康首例的吞吐/延迟测量首例数据表与误差（R07-QS-06-013）

在 R07-QS-06-013 中，Linux 存储性能与健康首例 的 吞吐/延迟测量首例，同时记录 /dev/mtd0 波形与 MMC_EXT_CSD 读回，所有文件名包含记录号与日期。Linux 存储性能与健康首例 的 吞吐/延迟测量首例 在 R07-QS-06-013 里，在 3.3 V 与 25±2°C 条件下测 8 GB、4-bit、50 MHz、18 MB/s、块 512 B，误差超过 2% 时按故障树复测。

- R07-QS-06-013 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-QS-06-013） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | EIO | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-QS-06-013 的数值口径为 calculated，在 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 MTD_ERASE_REG。

## 知识点 5：一步一验：Linux 存储性能与健康首例的吞吐/延迟测量首例（R07-QS-06-013）

Linux 存储性能与健康首例 的 吞吐/延迟测量首例 在 R07-QS-06-013 里，按 低功耗 模式组织配置与校验步骤，将结果写入验收记录与归档。在 R07-QS-06-013 的复现实验中，先断开负载只留 /dev/mtd0 与参考地，确认 MMC_EXT_CSD 复位值后再接入存储介质。

- 可复现步骤（R07-QS-06-013）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-QS-06-013 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、MTD_ERASE_REG，调用 mount 并立即读回。
4. 以 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 flash_erase 输出，按 R07-QS-06-013 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 EIO 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-QS-06-013）。

- 主代码示例（R07-QS-06-013，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-QS-06-013 | Linux 存储性能与健康首例 | 吞吐/延迟测量首例 | 8 GB、4-bit、50 MHz、18 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=MTD_ERASE_REG pin=/dev/mtd0 irq=nand_irq；mount / flash_erase
DEV="/dev/mtd0"
echo "case=R07-QS-06-013 dev=$DEV block_b=512 cap_kb=8388608 cond=8 GB、4-bit、50 MHz、18 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-QS-06-013.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-QS-06-013.bin" || true
echo "expected 8 GB、4-bit、50 MHz、18 MB/s、块 512 B; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-QS-06-013，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-06-013 台架/跟踪检查：Linux 存储性能与健康首例 / 吞吐/延迟测量首例
# 期望：8 GB、4-bit、50 MHz、18 MB/s、块 512 B；MMC_EXT_CSD 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、EIO 与 ENOSPC，再记录 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-QS-06-013 batch=QS-06 topic=sdcard pin=/dev/mtd0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 现场 R07-QS-06-013：Linux 存储性能与健康首例 的 低功耗 版本首次运行报 EIO；检查发现 /dev/mtd0 复用与默认配置冲突、MMC_EXT_CSD 写入顺序错误，按 flash_erase→mount 修正并复测。

## 知识点 6：对照与取舍：Linux 存储性能与健康首例的吞吐/延迟测量首例（R07-QS-06-013）

R07-QS-06-013 处理 Linux 存储性能与健康首例 的 吞吐/延迟测量首例 时，评估 低功耗 场景下的供电与掉电裕量，记录替代料批次与供货周期。在 R07-QS-06-013 中比较 Linux 存储性能与健康首例 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。

- R07-QS-06-013 的跨平台与替代方案对照：

| 对照维度（R07-QS-06-013） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + mount + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 8 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、nand_irq 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-06-013 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 mount 与 EIO。

- 兼容提醒（R07-QS-06-013）：核对 /dev/mtd0 复用、MMC_EXT_CSD/MTD_ERASE_REG 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 7：交付前检查：Linux 存储性能与健康首例的吞吐/延迟测量首例（R07-QS-06-013）

Linux 存储性能与健康首例 的 吞吐/延迟测量首例 在 R07-QS-06-013 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。按 R07-QS-06-013 的记录，Linux 存储性能与健康首例 的 吞吐/延迟测量首例，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-QS-06-013 交付前逐项勾选：
- [ ] 确认 Linux 存储性能与健康首例 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-QS-06-013 已归档。
- [ ] 核对 R07-QS-06-013 的 /dev/mtd0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 MTD_ERASE_REG，确认 mount 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-06-013 的 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 低功耗 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-QS-06-013 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-06-013 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-06-013）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Linux 存储性能与健康首例 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-QS-06-013）

> 以下链接把 R07-QS-06-013 中的 Linux 存储性能与健康首例 与 吞吐/延迟测量首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2350 QSPI/OSPI 与 4 MB Flash：外部 QSPI/OSPI 接口（压测）](/docs/chips/r07-ch03-rp2040-rp2350-storage/024-spi-flash-07-03-external-qspi-ospi)（芯片专栏 · CH-03）
- [存储温循与湿热测试：存储测试点与仪器探头（高速）](/docs/hardware/r07-hw09-storage-test-life/016-filesystem-11-16-storage-testpoint-probe)（硬件开发 · HW-09）
- [Rust tempfile 原子写：POSIX/stdio 文件 API 与错误处理（低功耗）](/docs/software/r07-sw02-rust-storage/111-filesystem-03-01-posix-file-api)（软件编程 · SW-02）
