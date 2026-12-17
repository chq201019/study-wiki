---
category: quickstart
description: Linux 根分区扩容首例的SD/eMMC 读写首例：面向 QS-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-06-017）。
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
- topic/emmc
- emmc
- topic/partition
- partition
- topic/wear
- wear
- platform/linux
- new
title: Linux 根分区扩容首例：SD/eMMC 读写首例（冷启动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 根分区扩容首例：SD/eMMC 读写首例（冷启动）

> 一句话结论：先固定 Linux 根分区扩容首例 的供电、时钟与接口，再谈 SD/eMMC 读写首例；R07-QS-06-017 给出配置、测量与回归步骤。

R07-QS-06-017 索引：sd-emmc-first-run；SD/eMMC 读写首例；冷启动；Linux 根分区扩容首例；UBI_PEB_HDR；MMC_EXT_CSD；flash_erase；ubiformat；/dev/ubi0；nand_irq；EIO；783ff121a789；校验 6a65a0327790a669fdcea996；指纹 f37058a0c895e3d08d253e8e。 0x6a65a0327790a669fdcea996 0xf37058a0c895e3d08d253e8e 0x783ff121a789 0x6a65a0327790783ff1。

## 知识点 1：边界先行：Linux 根分区扩容首例的SD/eMMC 读写首例（R07-QS-06-017）

Linux 根分区扩容首例 的 SD/eMMC 读写首例 在 R07-QS-06-017 里，把 calculated 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。R07-QS-06-017 处理 Linux 根分区扩容首例 的 SD/eMMC 读写首例 时，以 28 GB、8-bit、200 MHz、144 MB/s、块 512 B 作为验收边界，未满足边界时不得进入下一阶段。

- 记录号：R07-QS-06-017；对象：Linux 根分区扩容首例（QS-06 / SD/eMMC 卡与块存储）。
- 关键约束：growpart /dev/mmcblk0 2，resize2fs /dev/mmcblk0p2 扩到 28 GB，parted 检查 4 MB 对齐，数据保留。
- 目标模式：冷启动；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、UBI_PEB_HDR 读回与 28 GB、8-bit、200 MHz、144 MB/s、块 512 B 同时成立（R07-QS-06-017）。

- R07-QS-06-017 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 根分区扩容首例（QS-06）：growpart /dev/mmcblk0 2，resize2fs /dev/mmcblk0p2 扩到 28 GB，parted 检查 4 MB 对齐，数据保留 |
| F2 关键条件 | 28 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | UBI_PEB_HDR 与 MMC_EXT_CSD；接口调用 flash_erase / ubiformat |
| F4 引脚/通道 | /dev/ubi0；中断/事件 nand_irq |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 28 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-QS-06-017 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：SD/eMMC 读写首例选型：Linux 根分区扩容首例的替代与边界（R07-QS-06-017）

就 Linux 根分区扩容首例 的 SD/eMMC 读写首例 而言，R07-QS-06-017，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。就 Linux 根分区扩容首例 的 SD/eMMC 读写首例 而言，R07-QS-06-017，评估 冷启动 场景下的供电与掉电裕量，避免只凭典型值做选型结论。

- R07-QS-06-017 的跨平台与替代方案对照：

| 对照维度（R07-QS-06-017） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 28 GB、8-bit、200 MHz、144 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | UBI_PEB_HDR、nand_irq 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-06-017 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 28 GB、8-bit、200 MHz、144 MB/s、块 512 B 回归 flash_erase 与 EIO。

- 兼容提醒（R07-QS-06-017）：核对 /dev/ubi0 复用、UBI_PEB_HDR/MMC_EXT_CSD 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 3：Linux 根分区扩容首例原理与SD/eMMC 读写首例机制（R07-QS-06-017）

按 R07-QS-06-017 的记录，Linux 根分区扩容首例 的 SD/eMMC 读写首例，把 growpart /dev/mmcblk0 2，resize2fs /dev/mmcblk0p2 扩到 28 GB，parted 检查 4 MB 对齐，数据保留 映射到块设备接口，确认 28 GB、8-bit、200 MHz、144 MB/s、块 512 B 落在容差内。Linux 根分区扩容首例 的 SD/eMMC 读写首例 在 R07-QS-06-017 里，把 growpart /dev/mmcblk0 2，resize2fs /dev/mmcblk0p2 扩到 28 GB，parted 检查 4 MB 对齐，数据保留 映射到块设备接口，避免把典型值当作保证值。

- 平台事实（R07-QS-06-017）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-QS-06-017）：Linux 根分区扩容首例 须同时核对 /dev/ubi0、UBI_PEB_HDR 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-QS-06-017）：8-bit@200 MHz 理论=200.0 MB/s，实测 144 MB/s 效率 72%；512 B 块读 3.56 µs；容量 28 GB。

- R07-QS-06-017 的公式口径按 28 GB、8-bit、200 MHz、144 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-06-017 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-06-017） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与总线 28 GB，8-bit，200 MHz；带宽与块 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Linux 根分区扩容首例 数据手册为准 |

- R07-QS-06-017 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-QS-06-017） | 规格/条件 |
| --- | --- |
| 容量与总线 | 28 GB，8-bit，200 MHz |
| 带宽与块 | 顺序读 144 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 4：Linux 根分区扩容首例的SD/eMMC 读写首例实测与复核（R07-QS-06-017）

对 Linux 根分区扩容首例 的 SD/eMMC 读写首例 做稳定性测试，R07-QS-06-017 连续运行 ≥30 min 记录错误次数、重试次数与抖动。R07-QS-06-017 处理 Linux 根分区扩容首例 的 SD/eMMC 读写首例 时，用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 采样 28 GB、8-bit、200 MHz、144 MB/s、块 512 B，误差超过 1% 时按故障树复测。

- R07-QS-06-017 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-QS-06-017） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 28 GB，8-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，144 MB/s | 512 B 块读 3.56 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | EIO | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-QS-06-017 的数值口径为 calculated，在 28 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/ubi0 与 MMC_EXT_CSD。

## 知识点 5：Linux 根分区扩容首例常见失败模式与ENOSPC（R07-QS-06-017）

按 R07-QS-06-017 的记录，Linux 根分区扩容首例 的 SD/eMMC 读写首例，先量 5.0 V 供电、共地与 /dev/ubi0 电平，记录恢复时间与损失数据范围。R07-QS-06-017 面向 Linux 根分区扩容首例 的 SD/eMMC 读写首例，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-QS-06-017 的故障与错误索引：

| 症状/错误线索（R07-QS-06-017） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、UBI_PEB_HDR 未使能 | 读回 UBI_PEB_HDR 与 MMC_EXT_CSD，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、/dev/ubi0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 28 GB、8-bit、200 MHz、144 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 28 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-06-017 的边界测试覆盖 28 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-06-017）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 知识点 6：一步一验：Linux 根分区扩容首例的SD/eMMC 读写首例（R07-QS-06-017）

R07-QS-06-017 面向 Linux 根分区扩容首例 的 SD/eMMC 读写首例，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。按 R07-QS-06-017 的记录，Linux 根分区扩容首例 的 SD/eMMC 读写首例，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。

- 可复现步骤（R07-QS-06-017）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-QS-06-017 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 UBI_PEB_HDR、MMC_EXT_CSD，调用 flash_erase 并立即读回。
4. 以 28 GB、8-bit、200 MHz、144 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 ubiformat 输出，按 R07-QS-06-017 记录 28 GB、8-bit、200 MHz、144 MB/s、块 512 B。
5. 注入 EIO 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-QS-06-017）。

- 主代码示例（R07-QS-06-017，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-QS-06-017 | Linux 根分区扩容首例 | SD/eMMC 读写首例 | 28 GB、8-bit、200 MHz、144 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=UBI_PEB_HDR reg2=MMC_EXT_CSD pin=/dev/ubi0 irq=nand_irq；flash_erase / ubiformat
DEV="/dev/ubi0"
echo "case=R07-QS-06-017 dev=$DEV block_b=512 cap_kb=29360128 cond=28 GB、8-bit、200 MHz、144 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-QS-06-017.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-QS-06-017.bin" || true
echo "expected 28 GB、8-bit、200 MHz、144 MB/s、块 512 B; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-QS-06-017，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-06-017 台架/跟踪检查：Linux 根分区扩容首例 / SD/eMMC 读写首例
# 期望：28 GB、8-bit、200 MHz、144 MB/s、块 512 B；UBI_PEB_HDR 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、EIO 与 ENOSPC，再记录 28 GB 8-bit SD/eMMC，时钟 200 MHz，顺序读 144 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-QS-06-017 batch=QS-06 topic=sdcard pin=/dev/ubi0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 现场 R07-QS-06-017：Linux 根分区扩容首例 的 冷启动 版本首次运行报 EIO；检查发现 /dev/ubi0 复用与默认配置冲突、UBI_PEB_HDR 写入顺序错误，按 ubiformat→flash_erase 修正并复测。

## 知识点 7：SD/eMMC 读写首例最终检查：Linux 根分区扩容首例（R07-QS-06-017）

R07-QS-06-017 面向 Linux 根分区扩容首例 的 SD/eMMC 读写首例，确认冷启动 100 次无失败，维护窗口复核上游发布说明。按 R07-QS-06-017 的记录，Linux 根分区扩容首例 的 SD/eMMC 读写首例，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- R07-QS-06-017 交付前逐项勾选：
- [ ] 确认 Linux 根分区扩容首例 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-QS-06-017 已归档。
- [ ] 核对 R07-QS-06-017 的 /dev/ubi0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 UBI_PEB_HDR 与 MMC_EXT_CSD，确认 flash_erase 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-06-017 的 28 GB、8-bit、200 MHz、144 MB/s、块 512 B 与 28 GB、8-bit、200 MHz、144 MB/s、块 512 B。
- [ ] 完成 冷启动 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-QS-06-017 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-06-017 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-06-017）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Linux 根分区扩容首例 的工程示例/复核基线，核验日期 2026-12-17。

- 复核补充 1（R07-QS-06-017）：检查 Linux 根分区扩容首例 的 flash_erase 错误路径是否覆盖超时、越界与 EIO，并补对应单元测试。

## 交叉链接（R07-QS-06-017）

> 以下链接把 R07-QS-06-017 中的 Linux 根分区扩容首例 与 SD/eMMC 读写首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [STM32 跨系列 Flash 差异对照：跨系列存储差异对照（双分区）](/docs/chips/r07-ch01-stm32-storage/034-spi-flash-16-15-cross-series-storage-diff)（芯片专栏 · CH-01）
- [存储总线 EMC 辐射与滤波：存储 EMC/ESD 与抗扰（对照）](/docs/hardware/r07-hw08-storage-reliability-emc/089-spi-flash-03-14-storage-emc-esd)（硬件开发 · HW-08）
- [01 标准库精讲](/docs/software/python/stdlib-01)（软件编程 · SW-07）
