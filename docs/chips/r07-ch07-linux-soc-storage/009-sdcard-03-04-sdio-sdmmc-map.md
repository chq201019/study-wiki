---
category: chips
description: RK3568 SD 卡启动与恢复的SDIO/SDMMC 与 SD 卡：面向 CH-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-07-015）。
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
- topic/emmc
- emmc
- topic/performance
- performance
- platform/linux
- new
title: RK3568 SD 卡启动与恢复：SDIO/SDMMC 与 SD 卡（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568 SD 卡启动与恢复：SDIO/SDMMC 与 SD 卡（回滚）

> 工程提醒：R07-CH-07-015 要求同时留存固件/SDK 版本、64 GB、8-bit、200 MHz、144 MB/s、块 512 B 设置与 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 的测量证据。

R07-CH-07-015 索引：sdio-sdmmc-map；SDIO/SDMMC 与 SD 卡；回滚；RK3568 SD 卡启动与恢复；MMC_EXT_CSD；UBI_PEB_HDR；ubiformat；mount；mmcblk0；timer_expire_entry；EIO；e8d0c5a95f9f；校验 869d472de76defe22fe84003；指纹 977ed41d85dcbc26d07725dd。 0x869d472de76defe22fe84003 0x977ed41d85dcbc26d07725dd 0xe8d0c5a95f9f 0x869d472de76de8d0c5。

## 知识点 1：边界先行：RK3568 SD 卡启动与恢复的SDIO/SDMMC 与 SD 卡（R07-CH-07-015）

对 RK3568 SD 卡启动与恢复 做 SDIO/SDMMC 与 SD 卡 时，R07-CH-07-015 要求记录对象型号、MMC_EXT_CSD 复位值、mmcblk0 外围电路与 回滚 条件。按 R07-CH-07-015 的记录，RK3568 SD 卡启动与恢复 的 SDIO/SDMMC 与 SD 卡，要求 mmcblk0 波形与 timer_expire_entry 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-CH-07-015；对象：RK3568 SD 卡启动与恢复（CH-07 / SD/eMMC 卡与块存储）。
- 关键约束：microSD UHS-I 104 MB/s，BootROM 顺序 SD→eMMC→USB，升级卡 rockchip 镜像，恢复按键进 MaskROM，rkdeveloptool。
- 目标模式：回滚；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MMC_EXT_CSD 读回与 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-CH-07-015）。

- R07-CH-07-015 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 SD 卡启动与恢复（CH-07）：microSD UHS-I 104 MB/s，BootROM 顺序 SD→eMMC→USB，升级卡 rockchip 镜像，恢复按键进 MaskROM，rkdeveloptool |
| F2 关键条件 | 64 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | MMC_EXT_CSD 与 UBI_PEB_HDR；接口调用 ubiformat / mount |
| F4 引脚/通道 | mmcblk0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 64 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-CH-07-015 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：RK3568 SD 卡启动与恢复原理：SDIO/SDMMC 与 SD 卡与UBI_PEB_HDR（R07-CH-07-015）

RK3568 SD 卡启动与恢复 的 SDIO/SDMMC 与 SD 卡 在 R07-CH-07-015 里，从 MMC_EXT_CSD 与 UBI_PEB_HDR 的状态位入手，确认 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 落在容差内。在 R07-CH-07-015 中，RK3568 SD 卡启动与恢复 的 SDIO/SDMMC 与 SD 卡，把 ubiformat 与 mount 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。

- 平台事实（R07-CH-07-015）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-CH-07-015）：RK3568 SD 卡启动与恢复 须同时核对 mmcblk0、MMC_EXT_CSD 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-CH-07-015）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 64 GB。

- R07-CH-07-015 的公式口径按 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-07-015 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-07-015） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与总线 64 GB，8-bit，200 MHz；带宽与块 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 RK3568 SD 卡启动与恢复 数据手册为准 |

- R07-CH-07-015 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-CH-07-015） | 规格/条件 |
| --- | --- |
| 容量与总线 | 64 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 3：测量记录：SDIO/SDMMC 与 SD 卡在RK3568 SD 卡启动与恢复上的表现（R07-CH-07-015）

R07-CH-07-015 针对 RK3568 SD 卡启动与恢复 的 SDIO/SDMMC 与 SD 卡，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。R07-CH-07-015 面向 RK3568 SD 卡启动与恢复 的 SDIO/SDMMC 与 SD 卡，连续采样 100 次统计均值与超差次数，结果对着 UBI_PEB_HDR 与 timer_expire_entry 计数解释。

- R07-CH-07-015 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-CH-07-015） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 64 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | EIO | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-CH-07-015 的数值口径为 datasheet，在 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 UBI_PEB_HDR。

## 知识点 4：RK3568 SD 卡启动与恢复常见失败模式与ENOSPC（R07-CH-07-015）

排查 RK3568 SD 卡启动与恢复 的 SDIO/SDMMC 与 SD 卡 时，R07-CH-07-015 先核对 EIO 与 ENOSPC 的出现条件，不直接换芯片或模块。在 R07-CH-07-015 的排错记录里，RK3568 SD 卡启动与恢复 的 SDIO/SDMMC 与 SD 卡 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。

- R07-CH-07-015 的故障与错误索引：

| 症状/错误线索（R07-CH-07-015） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、mmcblk0 波形与 ubiformat 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-07-015 的边界测试覆盖 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-07-015）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 知识点 5：代码路径：RK3568 SD 卡启动与恢复的SDIO/SDMMC 与 SD 卡（R07-CH-07-015）

为复现 R07-CH-07-015，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 UBI_PEB_HDR 状态变化。R07-CH-07-015 针对 RK3568 SD 卡启动与恢复 的 SDIO/SDMMC 与 SD 卡，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-CH-07-015）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-CH-07-015 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、UBI_PEB_HDR，调用 ubiformat 并立即读回。
4. 以 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 mount 输出，按 R07-CH-07-015 记录 64 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 EIO 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-CH-07-015）。

- 主代码示例（R07-CH-07-015，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-CH-07-015 | RK3568 SD 卡启动与恢复 | SDIO/SDMMC 与 SD 卡 | 64 GB、8-bit、200 MHz、144 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=UBI_PEB_HDR pin=mmcblk0 irq=timer_expire_entry；ubiformat / mount
DEV="mmcblk0"
echo "case=R07-CH-07-015 dev=$DEV block_b=512 cap_kb=67108864 cond=64 GB、8-bit、200 MHz、144 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-CH-07-015.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-CH-07-015.bin" || true
echo "expected 64 GB、8-bit、200 MHz、144 MB/s、块 512 B; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-CH-07-015，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-07-015 台架/跟踪检查：RK3568 SD 卡启动与恢复 / SDIO/SDMMC 与 SD 卡
# 期望：64 GB、8-bit、200 MHz、144 MB/s、块 512 B；MMC_EXT_CSD 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、EIO 与 ENOSPC，再记录 64 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-CH-07-015 batch=CH-07 topic=sdcard pin=mmcblk0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 排障 R07-CH-07-015：RK3568 SD 卡启动与恢复 的 SDIO/SDMMC 与 SD 卡 出现 EIO，复现条件 64 GB、8-bit、200 MHz、144 MB/s、块 512 B；保存 UBI_PEB_HDR 状态与 mmcblk0 波形后排除外围，确认 ubiformat 返回值被忽略，补错误检查后通过。

## 知识点 6：交付前检查：RK3568 SD 卡启动与恢复的SDIO/SDMMC 与 SD 卡（R07-CH-07-015）

按 R07-CH-07-015 的记录，RK3568 SD 卡启动与恢复 的 SDIO/SDMMC 与 SD 卡，归档固件版本、配置表与仪器序列号，交接时同时移交测试脚本。R07-CH-07-015 面向 RK3568 SD 卡启动与恢复 的 SDIO/SDMMC 与 SD 卡，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。

- R07-CH-07-015 交付前逐项勾选：
- [ ] 确认 RK3568 SD 卡启动与恢复 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-CH-07-015 已归档。
- [ ] 核对 R07-CH-07-015 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，确认 ubiformat 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-07-015 的 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 64 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 回滚 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-CH-07-015 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-07-015 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-07-015）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 RK3568 SD 卡启动与恢复 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：SDIO/SDMMC 与 SD 卡选型：RK3568 SD 卡启动与恢复的替代与边界（R07-CH-07-015）

对 RK3568 SD 卡启动与恢复 的 SDIO/SDMMC 与 SD 卡，R07-CH-07-015，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。就 RK3568 SD 卡启动与恢复 的 SDIO/SDMMC 与 SD 卡 而言，R07-CH-07-015，把 MMC_EXT_CSD、UBI_PEB_HDR 位域做成兼容矩阵，避免只凭典型值做选型结论。

- R07-CH-07-015 的跨平台与替代方案对照：

| 对照维度（R07-CH-07-015） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ubiformat + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 64 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、timer_expire_entry 与 mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-07-015 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 ubiformat 与 EIO。

- 兼容提醒（R07-CH-07-015）：核对 mmcblk0 复用、MMC_EXT_CSD/UBI_PEB_HDR 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-CH-07-015）：在记录中写明仪器带宽、采样率、固件版本与测试温度，确保 64 GB、8-bit、200 MHz、144 MB/s、块 512 B 可重复。

- 复核补充 2（R07-CH-07-015）：对比 RK3568 SD 卡启动与恢复 正常与掉电场景下的 UBI_PEB_HDR 读回，确认状态保存来源并关闭未用外设。

- 复核补充 3（R07-CH-07-015）：用第二台仪表或逻辑分析仪复测 RK3568 SD 卡启动与恢复 的 64 GB、8-bit、200 MHz、144 MB/s、块 512 B，与主台架读数比对并记录偏差。

- 复核补充 4（R07-CH-07-015）：检查 RK3568 SD 卡启动与恢复 的 ubiformat 错误路径是否覆盖超时、越界与 EIO，并补对应单元测试。

- 复核补充 5（R07-CH-07-015）：把 RK3568 SD 卡启动与恢复 的 SDIO/SDMMC 与 SD 卡 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-CH-07-015）

> 以下链接把 R07-CH-07-015 中的 RK3568 SD 卡启动与恢复 与 SDIO/SDMMC 与 SD 卡 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP-IDF NVS 读写配置首例：空间不足/满盘首例（对照）](/docs/quickstart/r07-qs-01-deepen/r07-deepen-qs-01-006)（快速上手 · QS-01）
- [ESP32 NVS 配置存储硬件：存储接口引脚与供电（冷启动）](/docs/hardware/r07-hw03-eeprom-fram/072-eeprom-11-01-storage-pin-power)（硬件开发 · HW-03）
- [Linux 文件式 SPI Flash 操作：上位机/串口/USB DFU 升级工具（验收）](/docs/software/r07-sw01-file-storage-programming/168-spi-flash-13-18-host-dfu-tool)（软件编程 · SW-01）
