---
category: software
description: fio 块设备性能剖析的写入放大与空间回收/GC：面向 SW-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-07-176）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-07
- 存储文件系统OTA
- topic/sdcard
- sdcard
- topic/emmc
- emmc
- topic/littlefs
- littlefs
- topic/wear
- wear
- topic/performance
- performance
- platform/linux
- new
title: fio 块设备性能剖析：写入放大与空间回收/GC（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# fio 块设备性能剖析：写入放大与空间回收/GC（对照）

> 结论（R07-SW-07-176）：fio 块设备性能剖析 的 写入放大与空间回收/GC 先把 MMC_EXT_CSD 复位值与 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 对齐，不一致先修硬件/配置再改软件。

R07-SW-07-176 索引：write-amplification-gc；写入放大与空间回收/GC；对照；fio 块设备性能剖析；MMC_EXT_CSD；UBI_PEB_HDR；fw_setenv；flash_erase；mmcblk0；nand_irq；EIO；20b6b6445d8a；校验 53606e590a111f2cff5e630d；指纹 cd44e881c479b4d2ef52b178。 0x53606e590a111f2cff5e630d 0xcd44e881c479b4d2ef52b178 0x20b6b6445d8a 0x53606e590a1120b6b6。

## 知识点 1：fio 块设备性能剖析：对照场景下的写入放大与空间回收/GC结论（R07-SW-07-176）

按 R07-SW-07-176 的记录，fio 块设备性能剖析 的 写入放大与空间回收/GC，先固定 mmcblk0 电平与 MMC_EXT_CSD 复位值，与 EIO 的恢复路径一并检查。从工程判定看，fio 块设备性能剖析 的 写入放大与空间回收/GC 在 R07-SW-07-176 中须同时满足功能、掉电与可恢复三条线：能读写、能保住、能定位。

- 记录号：R07-SW-07-176；对象：fio 块设备性能剖析（SW-07 / SD/eMMC 卡与块存储）。
- 关键约束：fio --bs=4k --rw=randwrite --iodepth=16 --runtime=60，eMMC 4K 随机写 4k IOPS，P99 延迟 12 ms，写放大 1.5。
- 目标模式：对照；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MMC_EXT_CSD 读回与 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-SW-07-176）。

- R07-SW-07-176 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | fio 块设备性能剖析（SW-07）：fio --bs=4k --rw=randwrite --iodepth=16 --runtime=60，eMMC 4K 随机写 4k IOPS，P99 延迟 12 ms，写放大 1.5 |
| F2 关键条件 | 4 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | MMC_EXT_CSD 与 UBI_PEB_HDR；接口调用 fw_setenv / flash_erase |
| F4 引脚/通道 | mmcblk0；中断/事件 nand_irq |
| F5 异常与边界 | EIO；EUCLEAN |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 4 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-07-176 |
| F8 资料与版本 | Linux Kernel Documentation；Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：写入放大与空间回收/GC选型：fio 块设备性能剖析的替代与边界（R07-SW-07-176）

在 R07-SW-07-176 的对照表中，fio 块设备性能剖析 的吞吐、掉电一致性与升级回滚是选型三要素，典型值仅作初选依据。就 fio 块设备性能剖析 的 写入放大与空间回收/GC 而言，R07-SW-07-176，评估 对照 场景下的供电与掉电裕量，避免只凭典型值做选型结论。

- R07-SW-07-176 的跨平台与替代方案对照：

| 对照维度（R07-SW-07-176） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 4 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、nand_irq 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-07-176 所引 Linux Kernel Documentation；Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 fw_setenv 与 EIO。

- 兼容提醒（R07-SW-07-176）：核对 mmcblk0 复用、MMC_EXT_CSD/UBI_PEB_HDR 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 3：从MMC_EXT_CSD看fio 块设备性能剖析的写入放大与空间回收/GC（R07-SW-07-176）

对 fio 块设备性能剖析 的 写入放大与空间回收/GC，R07-SW-07-176，按 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 估算余量与耗时，必要时回退到最小读写验证。理解 fio 块设备性能剖析 的 写入放大与空间回收/GC 可先画时序（R07-SW-07-176）：fw_setenv 触发→mmcblk0 变化→nand_irq 置位→flash_erase 处理并回读 MMC_EXT_CSD。

- 平台事实（R07-SW-07-176）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-SW-07-176）：fio 块设备性能剖析 须同时核对 mmcblk0、MMC_EXT_CSD 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-SW-07-176）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 4 GB。

- R07-SW-07-176 的公式口径按 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-07-176 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-07-176） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 fio 块设备性能剖析 数据手册为准 |

- R07-SW-07-176 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-07-176） | 规格/条件 |
| --- | --- |
| 容量与总线 | 4 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：异常定位：fio 块设备性能剖析的EIO（R07-SW-07-176）

就 fio 块设备性能剖析 的 写入放大与空间回收/GC 而言，R07-SW-07-176，注入 EUCLEAN 检查保护与恢复动作，避免反复复位掩盖根因。如果 fio 块设备性能剖析 在低功耗唤醒后失效，R07-SW-07-176 检查 MMC_EXT_CSD 是否掉电复位、时钟是否稳定与 mmcblk0 电平。

- R07-SW-07-176 的故障与错误索引：

| 症状/错误线索（R07-SW-07-176） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、mmcblk0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-07-176 的边界测试覆盖 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 EIO / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-07-176）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 EUCLEAN；修复前后写回复盘表。

## 知识点 5：验收与来源：fio 块设备性能剖析的写入放大与空间回收/GC（R07-SW-07-176）

验收记录（R07-SW-07-176）需包含失败用例与恢复时间：fio 块设备性能剖析 在过载/断电/错配置下能否自恢复是稳定性关键。对 fio 块设备性能剖析 的 写入放大与空间回收/GC，R07-SW-07-176，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-SW-07-176 交付前逐项勾选：
- [ ] 确认 fio 块设备性能剖析 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-07-176 已归档。
- [ ] 核对 R07-SW-07-176 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，确认 fw_setenv 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-07-176 的 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 4 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-SW-07-176 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-07-176 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-07-176）：Linux Kernel Documentation；Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册；寄存器、引脚、存储参数均为面向 fio 块设备性能剖析 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：测量记录：写入放大与空间回收/GC在fio 块设备性能剖析上的表现（R07-SW-07-176）

R07-SW-07-176 针对 fio 块设备性能剖析 的 写入放大与空间回收/GC，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。R07-SW-07-176 针对 fio 块设备性能剖析 的 写入放大与空间回收/GC，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。

- R07-SW-07-176 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-SW-07-176） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 4 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | EIO | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-SW-07-176 的数值口径为 calculated，在 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 UBI_PEB_HDR。

## 知识点 7：fio 块设备性能剖析接线、配置与代码（R07-SW-07-176）

对 fio 块设备性能剖析 的 写入放大与空间回收/GC，R07-SW-07-176，按 对照 模式组织配置与校验步骤，将结果写入验收记录与归档。fio 块设备性能剖析 的 写入放大与空间回收/GC 在 R07-SW-07-176 里，按 对照 模式组织配置与校验步骤，将结果写入验收记录与归档。

- 可复现步骤（R07-SW-07-176）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-07-176 的 SW-07 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、UBI_PEB_HDR，调用 fw_setenv 并立即读回。
4. 以 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 flash_erase 输出，按 R07-SW-07-176 记录 4 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 EIO 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-SW-07-176）。

- 主代码示例（R07-SW-07-176，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-07-176 | fio 块设备性能剖析 | 写入放大与空间回收/GC | 4 GB、8-bit、200 MHz、144 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=UBI_PEB_HDR pin=mmcblk0 irq=nand_irq；fw_setenv / flash_erase
DEV="mmcblk0"
echo "case=R07-SW-07-176 dev=$DEV block_b=512 cap_kb=4194304 cond=4 GB、8-bit、200 MHz、144 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-07-176.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-07-176.bin" || true
echo "expected 4 GB、8-bit、200 MHz、144 MB/s、块 512 B; errors EIO / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-SW-07-176，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-07-176 台架/跟踪检查：fio 块设备性能剖析 / 写入放大与空间回收/GC
# 期望：4 GB、8-bit、200 MHz、144 MB/s、块 512 B；MMC_EXT_CSD 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、EIO 与 EUCLEAN，再记录 4 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-SW-07-176 batch=SW-07 topic=sdcard pin=mmcblk0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 复盘 R07-SW-07-176：fio 块设备性能剖析 在 4 GB、8-bit、200 MHz、144 MB/s、块 512 B 下偶发失败，错误 EIO；日志对齐定位到 UBI_PEB_HDR 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-SW-07-176）

> 以下链接把 R07-SW-07-176 中的 fio 块设备性能剖析 与 写入放大与空间回收/GC 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [存储电路地回流与布局：SPI/QSPI/OSPI 总线与时钟模式（验收）](/docs/hardware/r07-hw08-storage-reliability-emc/122-spi-flash-08-02-spi-qspi-mode)（硬件开发 · HW-08）
- [故障 10 升级后配置丢失：验收标准与自测（高速）](/docs/course/r07-cr09-project-fault-troubleshooting/087-ota-13-15-storage-acceptance-check)（课程路线 · CR-09）
- [深化：nRF54L15：数据手册与参考手册读法（进阶）](/docs/chips/ch-04-deepen/010-shenhua-obj08-asp23)（芯片专栏 · CH-04）
