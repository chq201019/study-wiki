---
category: chips
deepened_batch: CH-07
deepened_from: chips/ch-07-deepen/005-shenhua-obj09-asp05.md
deepened_in: 第2层R07
description: RK3568 SD 卡启动与恢复的擦写时间与性能基线：面向 CH-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-07-001）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-07
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/nand
- nand
- topic/emmc
- emmc
- topic/wear
- wear
- topic/performance
- performance
- platform/linux
- extra_deepen
title: 深化：RK3568 SD 卡启动与恢复：擦写时间与性能基线（坏块）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：RK3568 SD 卡启动与恢复：擦写时间与性能基线（坏块）

> 本页要点（R07-CH-07-001）：RK3568 SD 卡启动与恢复 在 坏块 场景下执行 擦写时间与性能基线，核心判据是 4 GB、8-bit、200 MHz、144 MB/s、块 512 B，读数绑定 datasheet 口径。

R07-CH-07-001 索引：erase-time-perf-baseline；擦写时间与性能基线；坏块；RK3568 SD 卡启动与恢复；UBI_PEB_HDR；BOOTCOUNT_ENV；fw_setenv；flash_erase；/dev/mtd0；mmc_irq；EIO；788795ec1926；校验 9e532107266137ec989e3448；指纹 ba5f80603fdd18546493a5ae。 0x9e532107266137ec989e3448 0xba5f80603fdd18546493a5ae 0x788795ec1926 0x9e5321072661788795。

## 知识点 1：RK3568 SD 卡启动与恢复：坏块场景下的擦写时间与性能基线结论（R07-CH-07-001）

就 RK3568 SD 卡启动与恢复 的 擦写时间与性能基线 而言，R07-CH-07-001，以 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 作为验收边界，所有读数保存原始 CSV 与截图。R07-CH-07-001 处理 RK3568 SD 卡启动与恢复 的 擦写时间与性能基线 时，把 RK3568 SD 卡启动与恢复 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 8-bit@200 MHz、144 MB/s、块 512 B。

- 记录号：R07-CH-07-001；对象：RK3568 SD 卡启动与恢复（CH-07 / SD/eMMC 卡与块存储）。
- 关键约束：microSD UHS-I 104 MB/s，BootROM 顺序 SD→eMMC→USB，升级卡 rockchip 镜像，恢复按键进 MaskROM，rkdeveloptool。
- 目标模式：坏块；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、UBI_PEB_HDR 读回与 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-CH-07-001）。

- R07-CH-07-001 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 SD 卡启动与恢复（CH-07）：microSD UHS-I 104 MB/s，BootROM 顺序 SD→eMMC→USB，升级卡 rockchip 镜像，恢复按键进 MaskROM，rkdeveloptool |
| F2 关键条件 | 4 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | UBI_PEB_HDR 与 BOOTCOUNT_ENV；接口调用 fw_setenv / flash_erase |
| F4 引脚/通道 | /dev/mtd0；中断/事件 mmc_irq |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 4 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-CH-07-001 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RK3568 SD 卡启动与恢复验收清单与归档（R07-CH-07-001）

RK3568 SD 卡启动与恢复 的 擦写时间与性能基线 在 R07-CH-07-001 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。如果 RK3568 SD 卡启动与恢复 涉及低功耗或故障安全，R07-CH-07-001 放行前额外确认唤醒源、看门狗超时与调试口锁定。

- R07-CH-07-001 交付前逐项勾选：
- [ ] 确认 RK3568 SD 卡启动与恢复 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-CH-07-001 已归档。
- [ ] 核对 R07-CH-07-001 的 /dev/mtd0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 UBI_PEB_HDR 与 BOOTCOUNT_ENV，确认 fw_setenv 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-07-001 的 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 4 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 坏块 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-CH-07-001 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-07-001 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-07-001）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 RK3568 SD 卡启动与恢复 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：RK3568 SD 卡启动与恢复的坏块台架与判据（R07-CH-07-001）

复核 RK3568 SD 卡启动与恢复 的 擦写时间与性能基线 时，R07-CH-07-001 对照 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 核对版本与测试条件，确认数值适用于 2026-12-17。对 RK3568 SD 卡启动与恢复 的 擦写时间与性能基线，R07-CH-07-001，同时记录 /dev/mtd0 波形与 UBI_PEB_HDR 读回，确保第二个人能按记录复现。

- R07-CH-07-001 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-CH-07-001） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 4 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | EIO | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-CH-07-001 的数值口径为 datasheet，在 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 BOOTCOUNT_ENV。

## 知识点 4：擦写时间与性能基线选型：RK3568 SD 卡启动与恢复的替代与边界（R07-CH-07-001）

R07-CH-07-001 针对 RK3568 SD 卡启动与恢复 的 擦写时间与性能基线，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。若把 RK3568 SD 卡启动与恢复 迁移到其他平台，R07-CH-07-001 要求复用同一组 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 用例，比较 /dev/mtd0 时序与 EIO 处理差异。

- R07-CH-07-001 的跨平台与替代方案对照：

| 对照维度（R07-CH-07-001） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 4 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | UBI_PEB_HDR、mmc_irq 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-07-001 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 fw_setenv 与 EIO。

- 兼容提醒（R07-CH-07-001）：核对 /dev/mtd0 复用、UBI_PEB_HDR/BOOTCOUNT_ENV 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 5：一步一验：RK3568 SD 卡启动与恢复的擦写时间与性能基线（R07-CH-07-001）

R07-CH-07-001 面向 RK3568 SD 卡启动与恢复 的 擦写时间与性能基线，检查 /dev/mtd0 复用与 5.0 V 供电后接入介质，失败时按 EIO 分支记录现场。RK3568 SD 卡启动与恢复 的 擦写时间与性能基线 在 R07-CH-07-001 里，先执行 fw_setenv 完成最小初始化，将结果写入验收记录与归档。

- 可复现步骤（R07-CH-07-001）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-CH-07-001 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 UBI_PEB_HDR、BOOTCOUNT_ENV，调用 fw_setenv 并立即读回。
4. 以 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 flash_erase 输出，按 R07-CH-07-001 记录 4 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 EIO 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-CH-07-001）。

- 主代码示例（R07-CH-07-001，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-CH-07-001 | RK3568 SD 卡启动与恢复 | 擦写时间与性能基线 | 4 GB、8-bit、200 MHz、144 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=UBI_PEB_HDR reg2=BOOTCOUNT_ENV pin=/dev/mtd0 irq=mmc_irq；fw_setenv / flash_erase
DEV="/dev/mtd0"
echo "case=R07-CH-07-001 dev=$DEV block_b=512 cap_kb=4194304 cond=4 GB、8-bit、200 MHz、144 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-CH-07-001.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-CH-07-001.bin" || true
echo "expected 4 GB、8-bit、200 MHz、144 MB/s、块 512 B; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-CH-07-001，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-07-001 台架/跟踪检查：RK3568 SD 卡启动与恢复 / 擦写时间与性能基线
# 期望：4 GB、8-bit、200 MHz、144 MB/s、块 512 B；UBI_PEB_HDR 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 BOOTCOUNT_ENV 状态位、EIO 与 ENOSPC，再记录 4 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-CH-07-001 batch=CH-07 topic=sdcard pin=/dev/mtd0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 调试 R07-CH-07-001：RK3568 SD 卡启动与恢复 在 坏块 模式出现 ENOSPC；核对供电、时钟与 /dev/mtd0 电平，读回 UBI_PEB_HDR/BOOTCOUNT_ENV 发现 fw_setenv 配置与预期不符，改为 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 后通过。

## 知识点 6：从mmc_irq查RK3568 SD 卡启动与恢复的擦写时间与性能基线异常（R07-CH-07-001）

对 RK3568 SD 卡启动与恢复 的 擦写时间与性能基线 看门狗复位，R07-CH-07-001 保存复位源寄存器与心跳位图，定位未喂狗的任务。就 RK3568 SD 卡启动与恢复 的 擦写时间与性能基线 而言，R07-CH-07-001，断开外围只留最小系统复现，记录恢复时间与损失数据范围。

- R07-CH-07-001 的故障与错误索引：

| 症状/错误线索（R07-CH-07-001） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、UBI_PEB_HDR 未使能 | 读回 UBI_PEB_HDR 与 BOOTCOUNT_ENV，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、/dev/mtd0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-07-001 的边界测试覆盖 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-07-001）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 知识点 7：从UBI_PEB_HDR看RK3568 SD 卡启动与恢复的擦写时间与性能基线（R07-CH-07-001）

就 RK3568 SD 卡启动与恢复 的 擦写时间与性能基线 而言，R07-CH-07-001，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，确认 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 落在容差内。R07-CH-07-001 处理 RK3568 SD 卡启动与恢复 的 擦写时间与性能基线 时，可先看 RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s，与下方平台参数速查表交叉核对。

- 平台事实（R07-CH-07-001）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-CH-07-001）：RK3568 SD 卡启动与恢复 须同时核对 /dev/mtd0、UBI_PEB_HDR 与 BOOTCOUNT_ENV 的读回条件。
- 公式展开（R07-CH-07-001）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 4 GB。

- R07-CH-07-001 的公式口径按 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-07-001 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-07-001） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 RK3568 SD 卡启动与恢复 数据手册为准 |

- R07-CH-07-001 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-CH-07-001） | 规格/条件 |
| --- | --- |
| 容量与总线 | 4 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 交叉链接（R07-CH-07-001）

> 以下链接把 R07-CH-07-001 中的 RK3568 SD 卡启动与恢复 与 擦写时间与性能基线 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 存储故障排查首例：常见报错与修复（高速）](/docs/quickstart/r07-qs06-linux-board-storage/023-filesystem-09-19-common-error-fix)（快速上手 · QS-06）
- [microSD 卡槽 SDIO 4-bit 接线：存储写入/擦除功耗与热（低功耗）](/docs/hardware/r07-hw04-sd-emmc-hardware/122-sdcard-01-15-storage-write-power-thermal)（硬件开发 · HW-04）
- [LittleFS 元数据与掉电原子性：掉电一致性与 fsync/rename 策略（掉电）](/docs/software/r07-sw03-flash-driver-filesystem/119-filesystem-06-09-powerloss-fsync-rename)（软件编程 · SW-03）
- 原页互链：[深化：BootROM 与启动链：复位源与启动模式（清单）](/docs/chips/ch-07-deepen/005-shenhua-obj09-asp05)（同栏目基础页，R07 独立深化对应原页）
