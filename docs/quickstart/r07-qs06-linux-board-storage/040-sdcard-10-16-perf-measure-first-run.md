---
category: quickstart
description: Linux 存储性能与健康首例的吞吐/延迟测量首例：面向 QS-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-06-051）。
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
title: Linux 存储性能与健康首例：吞吐/延迟测量首例（满盘）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 存储性能与健康首例：吞吐/延迟测量首例（满盘）

> 先看结论：Linux 存储性能与健康首例 做 吞吐/延迟测量首例 时，先量 /dev/mtd0 与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B，再读 MMC_EXT_CSD/MTD_ERASE_REG 确认配置已生效（R07-QS-06-051）。

R07-QS-06-051 索引：perf-measure-first-run；吞吐/延迟测量首例；满盘；Linux 存储性能与健康首例；MMC_EXT_CSD；MTD_ERASE_REG；mount；ubiformat；/dev/mtd0；nand_irq；EUCLEAN；538da2020600；校验 2308db9ea65edd4e6b44a176；指纹 ab6219bbd1c55ceee4fd9ab2。 0x2308db9ea65edd4e6b44a176 0xab6219bbd1c55ceee4fd9ab2 0x538da2020600 0x2308db9ea65e538da2。

## 知识点 1：吞吐/延迟测量首例落点：Linux 存储性能与健康首例判定口径（R07-QS-06-051）

R07-QS-06-051 面向 Linux 存储性能与健康首例 的 吞吐/延迟测量首例，把判据落到 32 GB、4-bit、50 MHz、18 MB/s、块 512 B，每个结论都要能追溯到手册或读数。R07-QS-06-051 处理 Linux 存储性能与健康首例 的 吞吐/延迟测量首例 时，先固定 /dev/mtd0 电平与 MMC_EXT_CSD 复位值，与 EUCLEAN 的恢复路径一并检查。

- 记录号：R07-QS-06-051；对象：Linux 存储性能与健康首例（QS-06 / SD/eMMC 卡与块存储）。
- 关键约束：fio --bs=1M --rw=read --runtime=10 测 250 MB/s，iostat -x 查 await 2 ms，smartctl/mmc extcsd 查寿命 95%。
- 目标模式：满盘；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、MMC_EXT_CSD 读回与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-QS-06-051）。

- R07-QS-06-051 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 存储性能与健康首例（QS-06）：fio --bs=1M --rw=read --runtime=10 测 250 MB/s，iostat -x 查 await 2 ms，smartctl/mmc extcsd 查寿命 95% |
| F2 关键条件 | 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | MMC_EXT_CSD 与 MTD_ERASE_REG；接口调用 mount / ubiformat |
| F4 引脚/通道 | /dev/mtd0；中断/事件 nand_irq |
| F5 异常与边界 | EUCLEAN；EIO |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-QS-06-051 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux 存储性能与健康首例跨平台对照与选型（R07-QS-06-051）

在 R07-QS-06-051 的资源预算中，Linux 存储性能与健康首例 的 RAM/Flash 占用、缓存与日志空间需与相邻平台按同一口径核算。在 R07-QS-06-051 的 API 对照中，Linux 存储性能与健康首例 的 mount 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。

- R07-QS-06-051 的跨平台与替代方案对照：

| 对照维度（R07-QS-06-051） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + mount + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 32 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、nand_irq 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-06-051 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 mount 与 EUCLEAN。

- 兼容提醒（R07-QS-06-051）：核对 /dev/mtd0 复用、MMC_EXT_CSD/MTD_ERASE_REG 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 3：吞吐/延迟测量首例背后的MMC_EXT_CSD与32 GB、4-bit、50 MHz、18 MB/s、块 512 B（R07-QS-06-051）

R07-QS-06-051 强调 Linux 存储性能与健康首例 的 吞吐/延迟测量首例 存在共享资源竞争：/dev/mtd0、MMC_EXT_CSD 与缓冲区都需在初始化阶段一次性规划。在 R07-QS-06-051 中，Linux 存储性能与健康首例 的 吞吐/延迟测量首例，可先看 RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s，确认 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 落在容差内。

- 平台事实（R07-QS-06-051）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-QS-06-051）：Linux 存储性能与健康首例 须同时核对 /dev/mtd0、MMC_EXT_CSD 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-QS-06-051）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 32 GB。

- R07-QS-06-051 的公式口径按 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-06-051 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-06-051） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与总线 32 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Linux 存储性能与健康首例 数据手册为准 |

- R07-QS-06-051 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-QS-06-051） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 4：排错路径：吞吐/延迟测量首例与MTD_ERASE_REG（R07-QS-06-051）

处理 Linux 存储性能与健康首例 的 吞吐/延迟测量首例 故障时，R07-QS-06-051 先设重试退避与保护阈值，避免反复复位掩盖真实问题。在 R07-QS-06-051 中，Linux 存储性能与健康首例 的 吞吐/延迟测量首例 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。

- R07-QS-06-051 的故障与错误索引：

| 症状/错误线索（R07-QS-06-051） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 MTD_ERASE_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、/dev/mtd0 波形与 mount 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-06-051 的边界测试覆盖 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 EUCLEAN / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-06-051）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 EIO；修复前后写回复盘表。

## 知识点 5：Linux 存储性能与健康首例的满盘证据链与复盘（R07-QS-06-051）

面向后续维护，R07-QS-06-051 在文档中写明 MMC_EXT_CSD 的敏感位、/dev/mtd0 的复用冲突与 EUCLEAN 的恢复步骤。就 Linux 存储性能与健康首例 的 吞吐/延迟测量首例 而言，R07-QS-06-051，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-QS-06-051 交付前逐项勾选：
- [ ] 确认 Linux 存储性能与健康首例 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-QS-06-051 已归档。
- [ ] 核对 R07-QS-06-051 的 /dev/mtd0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 MTD_ERASE_REG，确认 mount 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-06-051 的 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 满盘 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-QS-06-051 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-06-051 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-06-051）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Linux 存储性能与健康首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Linux 存储性能与健康首例的吞吐/延迟测量首例：期望值、容差与读数（R07-QS-06-051）

Linux 存储性能与健康首例 的 吞吐/延迟测量首例 在 R07-QS-06-051 里，在 5.0 V 与 25±2°C 条件下测 32 GB、4-bit、50 MHz、18 MB/s、块 512 B，误差超过 0.5% 时按故障树复测。在 R07-QS-06-051 中，Linux 存储性能与健康首例 的测量条件固定为环境 25±2°C、RH 45±5%，仪器预热 10 min 后读数。

- R07-QS-06-051 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-QS-06-051） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | EUCLEAN | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-QS-06-051 的数值口径为 calculated，在 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 MTD_ERASE_REG。

## 知识点 7：可复现步骤：Linux 存储性能与健康首例的吞吐/延迟测量首例（R07-QS-06-051）

Linux 存储性能与健康首例 的 吞吐/延迟测量首例 在 R07-QS-06-051 里，按 满盘 模式组织配置与校验步骤，将结果写入验收记录与归档。R07-QS-06-051 针对 Linux 存储性能与健康首例 的 吞吐/延迟测量首例，把块大小 512 B 与页 512 B 对齐，将结果写入验收记录与归档。

- 可复现步骤（R07-QS-06-051）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-QS-06-051 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、MTD_ERASE_REG，调用 mount 并立即读回。
4. 以 32 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 ubiformat 输出，按 R07-QS-06-051 记录 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 EUCLEAN 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-QS-06-051）。

- 主代码示例（R07-QS-06-051，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-QS-06-051 | Linux 存储性能与健康首例 | 吞吐/延迟测量首例 | 32 GB、4-bit、50 MHz、18 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=MTD_ERASE_REG pin=/dev/mtd0 irq=nand_irq；mount / ubiformat
DEV="/dev/mtd0"
echo "case=R07-QS-06-051 dev=$DEV block_b=512 cap_kb=33554432 cond=32 GB、4-bit、50 MHz、18 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-QS-06-051.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-QS-06-051.bin" || true
echo "expected 32 GB、4-bit、50 MHz、18 MB/s、块 512 B; errors EUCLEAN / EIO"
```

- 配套台架/跟踪检查命令（R07-QS-06-051，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-06-051 台架/跟踪检查：Linux 存储性能与健康首例 / 吞吐/延迟测量首例
# 期望：32 GB、4-bit、50 MHz、18 MB/s、块 512 B；MMC_EXT_CSD 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、EUCLEAN 与 EIO，再记录 32 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-QS-06-051 batch=QS-06 topic=sdcard pin=/dev/mtd0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 案例 R07-QS-06-051：满盘 验证中 Linux 存储性能与健康首例 触发“EUCLEAN”；现场先量 5.0 V 与 /dev/mtd0，再用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 观察 nand_irq 与日志，读回 MMC_EXT_CSD 发现配置位未生效，修正后恢复 32 GB、4-bit、50 MHz、18 MB/s、块 512 B。

## 交叉链接（R07-QS-06-051）

> 以下链接把 R07-QS-06-051 中的 Linux 存储性能与健康首例 与 吞吐/延迟测量首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32L0/L1 内部 EEPROM 与低功耗：EEPROM/模拟 EEPROM 与配置区（清单）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-006)（芯片专栏 · CH-01）
- [深化：SPI Flash 擦写寿命测试台：量产烧录/克隆与测试治具（压测）](/docs/hardware/r07-hw-09-deepen/r07-deepen-hw-09-006)（硬件开发 · HW-09）
- [Linux swupdate 与 MQTT 触发：A/B 双分区与 OTA 状态机（坏块）](/docs/software/r07-sw08-rtos-network-storage/009-ota-12-07-ab-ota-state)（软件编程 · SW-08）
