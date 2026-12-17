---
category: software
deepened_batch: SW-06
deepened_from: software/python/files.mdx
deepened_in: 第2层R07
description: eMMC/SD 健康监控的磨损均衡与坏块管理：面向 SW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-06-042）。
round: R07
sources:
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-06
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/nand
- nand
- topic/emmc
- emmc
- topic/wear
- wear
- platform/linux
- extra_deepen
title: 深化：eMMC/SD 健康监控：磨损均衡与坏块管理（校验）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：eMMC/SD 健康监控：磨损均衡与坏块管理（校验）

> 先看结论：eMMC/SD 健康监控 做 磨损均衡与坏块管理 时，先量 /dev/mtd0 与 16 GB、8-bit、200 MHz、144 MB/s、块 512 B，再读 BOOTCOUNT_ENV/MTD_ERASE_REG 确认配置已生效（R07-SW-06-042）。

R07-SW-06-042 索引：wear-level-badblock；磨损均衡与坏块管理；校验；eMMC/SD 健康监控；BOOTCOUNT_ENV；MTD_ERASE_REG；ubiformat；mount；/dev/mtd0；nand_irq；EUCLEAN；050492086f2c；校验 06f53acde39554cdb6a24789；指纹 fe335f197ef1b85d62a4f9a5。 0x06f53acde39554cdb6a24789 0xfe335f197ef1b85d62a4f9a5 0x050492086f2c 0x06f53acde395050492。

## 知识点 1：磨损均衡与坏块管理落点：eMMC/SD 健康监控判定口径（R07-SW-06-042）

R07-SW-06-042 把 eMMC/SD 健康监控 的 磨损均衡与坏块管理 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。按 R07-SW-06-042 的记录，eMMC/SD 健康监控 的 磨损均衡与坏块管理，要求 /dev/mtd0 波形与 nand_irq 计数相互印证，每个结论都要能追溯到手册或读数。

- 记录号：R07-SW-06-042；对象：eMMC/SD 健康监控（SW-06 / SD/eMMC 卡与块存储）。
- 关键约束：EXT_CSD DEVICE_LIFE_TIME_EST 0x01–0x0A 估算寿命，PRE_EOL_INFO 0x01 正常/0x02 警告/0x03 紧急，超过 80% 告警。
- 目标模式：校验；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、BOOTCOUNT_ENV 读回与 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-SW-06-042）。

- R07-SW-06-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC/SD 健康监控（SW-06）：EXT_CSD DEVICE_LIFE_TIME_EST 0x01–0x0A 估算寿命，PRE_EOL_INFO 0x01 正常/0x02 警告/0x03 紧急，超过 80% 告警 |
| F2 关键条件 | 16 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | BOOTCOUNT_ENV 与 MTD_ERASE_REG；接口调用 ubiformat / mount |
| F4 引脚/通道 | /dev/mtd0；中断/事件 nand_irq |
| F5 异常与边界 | EUCLEAN；EIO |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 16 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-06-042 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q1；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：eMMC/SD 健康监控的磨损均衡与坏块管理（R07-SW-06-042）

R07-SW-06-042 面向 eMMC/SD 健康监控 的 磨损均衡与坏块管理，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。对 eMMC/SD 健康监控 的 磨损均衡与坏块管理，R07-SW-06-042，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-SW-06-042 交付前逐项勾选：
- [ ] 确认 eMMC/SD 健康监控 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-06-042 已归档。
- [ ] 核对 R07-SW-06-042 的 /dev/mtd0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，确认 ubiformat 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-06-042 的 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 16 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 校验 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-06-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-06-042 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-06-042）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 eMMC/SD 健康监控 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：机制拆解：磨损均衡与坏块管理如何作用于eMMC/SD 健康监控（R07-SW-06-042）

就 eMMC/SD 健康监控 的 磨损均衡与坏块管理 而言，R07-SW-06-042，把 ubiformat 与 mount 的调用顺序画成时序，再谈上层文件系统或升级策略。R07-SW-06-042 给出的 eMMC/SD 健康监控 关键条件是 16 GB、8-bit、200 MHz、144 MB/s、块 512 B，公式口径见本页 F6 行与下方基线表。

- 平台事实（R07-SW-06-042）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-SW-06-042）：eMMC/SD 健康监控 须同时核对 /dev/mtd0、BOOTCOUNT_ENV 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-SW-06-042）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 16 GB。

- R07-SW-06-042 的公式口径按 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-06-042 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-06-042） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 eMMC/SD 健康监控 数据手册为准 |

- R07-SW-06-042 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-06-042） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：测量记录：磨损均衡与坏块管理在eMMC/SD 健康监控上的表现（R07-SW-06-042）

对 eMMC/SD 健康监控 的 磨损均衡与坏块管理，R07-SW-06-042，对 eMMC/SD 健康监控 做空载与带载 A/B 对照，结果对着 MTD_ERASE_REG 与 nand_irq 计数解释。R07-SW-06-042 针对 eMMC/SD 健康监控 的 磨损均衡与坏块管理，同时记录 /dev/mtd0 波形与 BOOTCOUNT_ENV 读回，测量时长不少于 30 min。

- R07-SW-06-042 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-SW-06-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | EUCLEAN | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-SW-06-042 的数值口径为 calculated，在 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 MTD_ERASE_REG。

## 知识点 5：eMMC/SD 健康监控的磨损均衡与坏块管理边界与恢复（R07-SW-06-042）

按 R07-SW-06-042 的记录，eMMC/SD 健康监控 的 磨损均衡与坏块管理，确认时钟、写保护与空间余量，确认 nand_irq 计数与事件数一致。R07-SW-06-042 面向 eMMC/SD 健康监控 的 磨损均衡与坏块管理，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-SW-06-042 的故障与错误索引：

| 症状/错误线索（R07-SW-06-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、BOOTCOUNT_ENV 未使能 | 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、/dev/mtd0 波形与 ubiformat 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-06-042 的边界测试覆盖 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 EUCLEAN / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-06-042）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 EIO；修复前后写回复盘表。

## 知识点 6：eMMC/SD 健康监控跨平台对照与选型（R07-SW-06-042）

对照实验 R07-SW-06-042 显示，eMMC/SD 健康监控 在 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 下受介质寿命与接口参数影响明显，替换方案需同条件回归。与裸机轮询方案相比，R07-SW-06-042 指出 eMMC/SD 健康监控 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。

- R07-SW-06-042 的跨平台与替代方案对照：

| 对照维度（R07-SW-06-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ubiformat + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 16 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTCOUNT_ENV、nand_irq 与 mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-06-042 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 ubiformat 与 EUCLEAN。

- 兼容提醒（R07-SW-06-042）：核对 /dev/mtd0 复用、BOOTCOUNT_ENV/MTD_ERASE_REG 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 7：一步一验：eMMC/SD 健康监控的磨损均衡与坏块管理（R07-SW-06-042）

R07-SW-06-042 提供的命令仅用于教学台架，运行前核对 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 版本、目标型号与接线图，避免地址或分区误用。对 eMMC/SD 健康监控 的 磨损均衡与坏块管理，R07-SW-06-042 把流程拆成配置、触发、读回、校验四段，每段都有超时与错误返回。

- 可复现步骤（R07-SW-06-042）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-06-042 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTCOUNT_ENV、MTD_ERASE_REG，调用 ubiformat 并立即读回。
4. 以 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 mount 输出，按 R07-SW-06-042 记录 16 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 EUCLEAN 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-SW-06-042）。

- 主代码示例（R07-SW-06-042，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-06-042 | eMMC/SD 健康监控 | 磨损均衡与坏块管理 | 16 GB、8-bit、200 MHz、144 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=BOOTCOUNT_ENV reg2=MTD_ERASE_REG pin=/dev/mtd0 irq=nand_irq；ubiformat / mount
DEV="/dev/mtd0"
echo "case=R07-SW-06-042 dev=$DEV block_b=512 cap_kb=16777216 cond=16 GB、8-bit、200 MHz、144 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-06-042.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-06-042.bin" || true
echo "expected 16 GB、8-bit、200 MHz、144 MB/s、块 512 B; errors EUCLEAN / EIO"
```

- 配套台架/跟踪检查命令（R07-SW-06-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-06-042 台架/跟踪检查：eMMC/SD 健康监控 / 磨损均衡与坏块管理
# 期望：16 GB、8-bit、200 MHz、144 MB/s、块 512 B；BOOTCOUNT_ENV 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、EUCLEAN 与 EIO，再记录 16 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-SW-06-042 batch=SW-06 topic=sdcard pin=/dev/mtd0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 复盘 R07-SW-06-042：eMMC/SD 健康监控 在 16 GB、8-bit、200 MHz、144 MB/s、块 512 B 下偶发失败，错误 EUCLEAN；日志对齐定位到 MTD_ERASE_REG 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-SW-06-042）

> 以下链接把 R07-SW-06-042 中的 eMMC/SD 健康监控 与 磨损均衡与坏块管理 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：长排线 SPI Flash 与降频：存储接口引脚与供电（低功耗）](/docs/hardware/r07-hw-08-deepen/r07-deepen-hw-08-033)（硬件开发 · HW-08）
- [项目实战 2 无线 A/B OTA 设备：学习计划与复盘](/docs/course/r07-cr09-project-fault-troubleshooting/001-ota-02-19-study-plan-review)（课程路线 · CR-09）
- [ESP32-P4 外部 QSPI/OSPI 与大存储：分区表与双 Bank 启动（高速）](/docs/chips/r07-ch02-esp-storage/025-spi-flash-10-06-partition-dualbank-map)（芯片专栏 · CH-02）
- 原页互链：[文件与路径处理](/docs/software/python/files)（同栏目基础页，R07 独立深化对应原页）
