---
category: software
description: eMMC/SD 健康监控的磨损均衡与坏块管理：面向 SW-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-06-143）。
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
- topic/powerloss
- powerloss
- topic/wear
- wear
- platform/linux
- new
title: eMMC/SD 健康监控：磨损均衡与坏块管理（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# eMMC/SD 健康监控：磨损均衡与坏块管理（掉电）

> 适用边界：R07-SW-06-143 讨论 eMMC/SD 健康监控 的 磨损均衡与坏块管理，32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms，超出边界须按新条件重算。

R07-SW-06-143 索引：wear-level-badblock；磨损均衡与坏块管理；掉电；eMMC/SD 健康监控；UBI_PEB_HDR；MTD_ERASE_REG；mount；ubiformat；mmcblk0；mmc_irq；ENOSPC；74ccfd4c50fc；校验 395179ff4eccbf9263f71db2；指纹 59b903b5861163571eca8fa8。 0x395179ff4eccbf9263f71db2 0x59b903b5861163571eca8fa8 0x74ccfd4c50fc 0x395179ff4ecc74ccfd。

## 知识点 1：eMMC/SD 健康监控 · 磨损均衡与坏块管理：掉电结论与边界（R07-SW-06-143）

面向 eMMC/SD 健康监控 的 磨损均衡与坏块管理，R07-SW-06-143 不用“应该能跑”判断，而要求 mmcblk0 波形、UBI_PEB_HDR 读回与日志三类证据。在 R07-SW-06-143 中，eMMC/SD 健康监控 的 磨损均衡与坏块管理，以 1.8 V 供电与 MTD_ERASE_REG 状态为起判条件，超出条件需要重新计算 8-bit@200 MHz、144 MB/s、块 512 B。

- 记录号：R07-SW-06-143；对象：eMMC/SD 健康监控（SW-06 / SD/eMMC 卡与块存储）。
- 关键约束：EXT_CSD DEVICE_LIFE_TIME_EST 0x01–0x0A 估算寿命，PRE_EOL_INFO 0x01 正常/0x02 警告/0x03 紧急，超过 80% 告警。
- 目标模式：掉电；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、UBI_PEB_HDR 读回与 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-SW-06-143）。

- R07-SW-06-143 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | eMMC/SD 健康监控（SW-06）：EXT_CSD DEVICE_LIFE_TIME_EST 0x01–0x0A 估算寿命，PRE_EOL_INFO 0x01 正常/0x02 警告/0x03 紧急，超过 80% 告警 |
| F2 关键条件 | 32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | UBI_PEB_HDR 与 MTD_ERASE_REG；接口调用 mount / ubiformat |
| F4 引脚/通道 | mmcblk0；中断/事件 mmc_irq |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 32 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-06-143 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q1；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：eMMC/SD 健康监控的磨损均衡与坏块管理实测与复核（R07-SW-06-143）

就 eMMC/SD 健康监控 的 磨损均衡与坏块管理 而言，R07-SW-06-143，对 eMMC/SD 健康监控 做空载与带载 A/B 对照，与基线表逐项核对后再签字。对 eMMC/SD 健康监控 的 磨损均衡与坏块管理，R07-SW-06-143，对 eMMC/SD 健康监控 做空载与带载 A/B 对照，结果对着 MTD_ERASE_REG 与 mmc_irq 计数解释。

- R07-SW-06-143 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-SW-06-143） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 32 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | ENOSPC | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-SW-06-143 的数值口径为 datasheet，在 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 MTD_ERASE_REG。

## 知识点 3：从UBI_PEB_HDR看eMMC/SD 健康监控的磨损均衡与坏块管理（R07-SW-06-143）

按 R07-SW-06-143 的记录，eMMC/SD 健康监控 的 磨损均衡与坏块管理，用 mmcblk0 电平变化解释 mmc_irq 触发，把结论写进 F6 公式行与基线表。按 R07-SW-06-143 的记录，eMMC/SD 健康监控 的 磨损均衡与坏块管理，从 UBI_PEB_HDR 与 MTD_ERASE_REG 的状态位入手，把结论写进 F6 公式行与基线表。

- 平台事实（R07-SW-06-143）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-SW-06-143）：eMMC/SD 健康监控 须同时核对 mmcblk0、UBI_PEB_HDR 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-SW-06-143）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 32 GB。

- R07-SW-06-143 的公式口径按 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-06-143 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-06-143） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 eMMC/SD 健康监控 数据手册为准 |

- R07-SW-06-143 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-06-143） | 规格/条件 |
| --- | --- |
| 容量与总线 | 32 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 4：eMMC/SD 健康监控在寿命、速率与掉电间的权衡（R07-SW-06-143）

eMMC/SD 健康监控 的 磨损均衡与坏块管理 在 R07-SW-06-143 里，检查 mount 与 ubiformat 的超时单位与返回码，最终以台架数据而非文档标称值决策。在 R07-SW-06-143 中，eMMC/SD 健康监控 的 磨损均衡与坏块管理，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-SW-06-143 的跨平台与替代方案对照：

| 对照维度（R07-SW-06-143） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + mount + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 32 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | UBI_PEB_HDR、mmc_irq 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-06-143 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 mount 与 ENOSPC。

- 兼容提醒（R07-SW-06-143）：核对 mmcblk0 复用、UBI_PEB_HDR/MTD_ERASE_REG 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 5：eMMC/SD 健康监控的磨损均衡与坏块管理边界与恢复（R07-SW-06-143）

按 R07-SW-06-143 的记录，eMMC/SD 健康监控 的 磨损均衡与坏块管理，注入 EUCLEAN 检查保护与恢复动作，恢复后按同一组用例回归。在 R07-SW-06-143 中，eMMC/SD 健康监控 的 磨损均衡与坏块管理，对比正常与失败现场的 UBI_PEB_HDR 读回，修复后追加一条回归测试。

- R07-SW-06-143 的故障与错误索引：

| 症状/错误线索（R07-SW-06-143） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、UBI_PEB_HDR 未使能 | 读回 UBI_PEB_HDR 与 MTD_ERASE_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、mmcblk0 波形与 mount 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-06-143 的边界测试覆盖 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-06-143）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 知识点 6：磨损均衡与坏块管理实操：eMMC/SD 健康监控接线与初始化（R07-SW-06-143）

R07-SW-06-143 提供的命令仅用于教学台架，运行前核对 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 版本、目标型号与接线图，避免地址或分区误用。对 eMMC/SD 健康监控 的 磨损均衡与坏块管理，R07-SW-06-143，按 掉电 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-06-143）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-06-143 的 SW-06 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 UBI_PEB_HDR、MTD_ERASE_REG，调用 mount 并立即读回。
4. 以 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 ubiformat 输出，按 R07-SW-06-143 记录 32 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 ENOSPC 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-SW-06-143）。

- 主代码示例（R07-SW-06-143，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-06-143 | eMMC/SD 健康监控 | 磨损均衡与坏块管理 | 32 GB、8-bit、200 MHz、144 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=UBI_PEB_HDR reg2=MTD_ERASE_REG pin=mmcblk0 irq=mmc_irq；mount / ubiformat
DEV="mmcblk0"
echo "case=R07-SW-06-143 dev=$DEV block_b=512 cap_kb=33554432 cond=32 GB、8-bit、200 MHz、144 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-06-143.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-06-143.bin" || true
echo "expected 32 GB、8-bit、200 MHz、144 MB/s、块 512 B; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-SW-06-143，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-06-143 台架/跟踪检查：eMMC/SD 健康监控 / 磨损均衡与坏块管理
# 期望：32 GB、8-bit、200 MHz、144 MB/s、块 512 B；UBI_PEB_HDR 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、ENOSPC 与 EUCLEAN，再记录 32 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-SW-06-143 batch=SW-06 topic=sdcard pin=mmcblk0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 现场 R07-SW-06-143：eMMC/SD 健康监控 的 掉电 版本首次运行报 ENOSPC；检查发现 mmcblk0 复用与默认配置冲突、UBI_PEB_HDR 写入顺序错误，按 ubiformat→mount 修正并复测。

## 知识点 7：eMMC/SD 健康监控的磨损均衡与坏块管理归档与下一步（R07-SW-06-143）

按 R07-SW-06-143 的记录，eMMC/SD 健康监控 的 磨损均衡与坏块管理，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。最后检查 eMMC/SD 健康监控 的跨栏目链接与资料来源，R07-SW-06-143 确认寄存器名、引脚号与版本说明与当前页面一致。

- R07-SW-06-143 交付前逐项勾选：
- [ ] 确认 eMMC/SD 健康监控 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-06-143 已归档。
- [ ] 核对 R07-SW-06-143 的 mmcblk0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 UBI_PEB_HDR 与 MTD_ERASE_REG，确认 mount 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-06-143 的 32 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 32 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 掉电 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-SW-06-143 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-06-143 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-06-143）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 eMMC/SD 健康监控 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-06-143）

> 以下链接把 R07-SW-06-143 中的 eMMC/SD 健康监控 与 磨损均衡与坏块管理 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：坏块扫描与标记：Flash 寿命/坏块与数据保留（量产）](/docs/hardware/r07-hw-09-deepen/r07-deepen-hw-09-021)（硬件开发 · HW-09）
- [硬件路线第 6 站双 Bank 与 BOOT：中英术语与手册阅读（冷启动）](/docs/course/r07-cr05-hardware-storage-roadmap/033-ota-06-18-bilingual-datasheet-terms)（课程路线 · CR-05）
- [RK3568 eMMC 与 A/B rootfs：分区表与双 Bank 启动（坏块）](/docs/chips/r07-ch07-linux-soc-storage/027-ota-02-06-partition-dualbank-map)（芯片专栏 · CH-07）
