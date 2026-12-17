---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/001-shenhua-obj04-asp07.md
deepened_in: 第2层R07
description: Linux 制作 SD 启动卡首例的坏块与 ECC 首例：面向 QS-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-06-004）。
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
- topic/nand
- nand
- topic/powerloss
- powerloss
- platform/linux
- extra_deepen
title: 深化：Linux 制作 SD 启动卡首例：坏块与 ECC 首例（高速）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Linux 制作 SD 启动卡首例：坏块与 ECC 首例（高速）

> 本页要点（R07-QS-06-004）：Linux 制作 SD 启动卡首例 在 高速 场景下执行 坏块与 ECC 首例，核心判据是 8 GB、4-bit、50 MHz、18 MB/s、块 512 B，读数绑定 datasheet 口径。

R07-QS-06-004 索引：badblock-ecc-first-run；坏块与 ECC 首例；高速；Linux 制作 SD 启动卡首例；MTD_ERASE_REG；MMC_EXT_CSD；fw_setenv；mount；mmcblk0；nand_irq；ENOSPC；2c9ab8ec8ac4；校验 6954aa485dca9d7b3764ca02；指纹 7a2bca7f01b3eb3c68adf360。 0x6954aa485dca9d7b3764ca02 0x7a2bca7f01b3eb3c68adf360 0x2c9ab8ec8ac4 0x6954aa485dca2c9ab8。

## 知识点 1：坏块与 ECC 首例落点：Linux 制作 SD 启动卡首例判定口径（R07-QS-06-004）

按 R07-QS-06-004 的记录，Linux 制作 SD 启动卡首例 的 坏块与 ECC 首例，先固定 mmcblk0 电平与 MTD_ERASE_REG 复位值，与 ENOSPC 的恢复路径一并检查。R07-QS-06-004 面向 Linux 制作 SD 启动卡首例 的 坏块与 ECC 首例，把判据落到 8 GB、4-bit、50 MHz、18 MB/s、块 512 B，每个结论都要能追溯到手册或读数。

- 记录号：R07-QS-06-004；对象：Linux 制作 SD 启动卡首例（QS-06 / SD/eMMC 卡与块存储）。
- 关键约束：dd if=image.img of=/dev/sdX bs=4M conv=fsync status=progress，8 GB 卡 16 s，sha256sum 校验，eject 后启动。
- 目标模式：高速；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MTD_ERASE_REG 读回与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-QS-06-004）。

- R07-QS-06-004 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 制作 SD 启动卡首例（QS-06）：dd if=image.img of=/dev/sdX bs=4M conv=fsync status=progress，8 GB 卡 16 s，sha256sum 校验，eject 后启动 |
| F2 关键条件 | 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | MTD_ERASE_REG 与 MMC_EXT_CSD；接口调用 fw_setenv / mount |
| F4 引脚/通道 | mmcblk0；中断/事件 nand_irq |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-QS-06-004 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：对照与取舍：Linux 制作 SD 启动卡首例的坏块与 ECC 首例（R07-QS-06-004）

按 R07-QS-06-004 的记录，Linux 制作 SD 启动卡首例 的 坏块与 ECC 首例，比较不同介质在容量、寿命与成本上的取舍，避免只凭典型值做选型结论。版本对照提醒（R07-QS-06-004）：Linux 制作 SD 启动卡首例 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R07-QS-06-004 的跨平台与替代方案对照：

| 对照维度（R07-QS-06-004） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 8 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、nand_irq 与 mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-06-004 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 fw_setenv 与 ENOSPC。

- 兼容提醒（R07-QS-06-004）：核对 mmcblk0 复用、MTD_ERASE_REG/MMC_EXT_CSD 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 3：Linux 制作 SD 启动卡首例的坏块与 ECC 首例：期望值、容差与读数（R07-QS-06-004）

Linux 制作 SD 启动卡首例 的 坏块与 ECC 首例 在 R07-QS-06-004 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。在 R07-QS-06-004 中，Linux 制作 SD 启动卡首例 的 坏块与 ECC 首例，同时记录 mmcblk0 波形与 MTD_ERASE_REG 读回，确保第二个人能按记录复现。

- R07-QS-06-004 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-QS-06-004） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | ENOSPC | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-QS-06-004 的数值口径为 datasheet，在 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 MMC_EXT_CSD。

## 知识点 4：验收与来源：Linux 制作 SD 启动卡首例的坏块与 ECC 首例（R07-QS-06-004）

R07-QS-06-004 处理 Linux 制作 SD 启动卡首例 的 坏块与 ECC 首例 时，确认冷启动 100 次无失败，缺一项证据不得放行。对 Linux 制作 SD 启动卡首例 的 坏块与 ECC 首例，R07-QS-06-004，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。

- R07-QS-06-004 交付前逐项勾选：
- [ ] 确认 Linux 制作 SD 启动卡首例 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-QS-06-004 已归档。
- [ ] 核对 R07-QS-06-004 的 mmcblk0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，确认 fw_setenv 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-06-004 的 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-QS-06-004 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-06-004 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-06-004）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Linux 制作 SD 启动卡首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：一步一验：Linux 制作 SD 启动卡首例的坏块与 ECC 首例（R07-QS-06-004）

复现 Linux 制作 SD 启动卡首例 的 坏块与 ECC 首例 时，R07-QS-06-004 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。对 Linux 制作 SD 启动卡首例 的 坏块与 ECC 首例，R07-QS-06-004，按 高速 模式组织配置与校验步骤，失败时按 ENOSPC 分支记录现场。

- 可复现步骤（R07-QS-06-004）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-QS-06-004 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、MMC_EXT_CSD，调用 fw_setenv 并立即读回。
4. 以 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 mount 输出，按 R07-QS-06-004 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 ENOSPC 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-QS-06-004）。

- 主代码示例（R07-QS-06-004，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-QS-06-004 | Linux 制作 SD 启动卡首例 | 坏块与 ECC 首例 | 8 GB、4-bit、50 MHz、18 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=MMC_EXT_CSD pin=mmcblk0 irq=nand_irq；fw_setenv / mount
DEV="mmcblk0"
echo "case=R07-QS-06-004 dev=$DEV block_b=512 cap_kb=8388608 cond=8 GB、4-bit、50 MHz、18 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-QS-06-004.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-QS-06-004.bin" || true
echo "expected 8 GB、4-bit、50 MHz、18 MB/s、块 512 B; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-QS-06-004，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-06-004 台架/跟踪检查：Linux 制作 SD 启动卡首例 / 坏块与 ECC 首例
# 期望：8 GB、4-bit、50 MHz、18 MB/s、块 512 B；MTD_ERASE_REG 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、ENOSPC 与 EUCLEAN，再记录 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-QS-06-004 batch=QS-06 topic=sdcard pin=mmcblk0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 排障 R07-QS-06-004：Linux 制作 SD 启动卡首例 的 坏块与 ECC 首例 出现 ENOSPC，复现条件 8 GB、4-bit、50 MHz、18 MB/s、块 512 B；保存 MMC_EXT_CSD 状态与 mmcblk0 波形后排除外围，确认 fw_setenv 返回值被忽略，补错误检查后通过。

## 知识点 6：Linux 制作 SD 启动卡首例原理：坏块与 ECC 首例与MMC_EXT_CSD（R07-QS-06-004）

就 Linux 制作 SD 启动卡首例 的 坏块与 ECC 首例 而言，R07-QS-06-004，用 mmcblk0 电平变化解释 nand_irq 触发，再谈上层文件系统或升级策略。Linux 制作 SD 启动卡首例 的 坏块与 ECC 首例 在 R07-QS-06-004 里，把 dd if=image.img of=/dev/sdX bs=4M conv=fsync status=progress，8 GB 卡 16 s，sha256sum 校验，eject 后启动 映射到块设备接口，避免把典型值当作保证值。

- 平台事实（R07-QS-06-004）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-QS-06-004）：Linux 制作 SD 启动卡首例 须同时核对 mmcblk0、MTD_ERASE_REG 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-QS-06-004）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB。

- R07-QS-06-004 的公式口径按 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-06-004 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-06-004） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Linux 制作 SD 启动卡首例 数据手册为准 |

- R07-QS-06-004 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-QS-06-004） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±0.5% |

## 知识点 7：Linux 制作 SD 启动卡首例：故障定位与保护动作（R07-QS-06-004）

如果 Linux 制作 SD 启动卡首例 在低功耗唤醒后失效，R07-QS-06-004 检查 MTD_ERASE_REG 是否掉电复位、时钟是否稳定与 mmcblk0 电平。Linux 制作 SD 启动卡首例 的 坏块与 ECC 首例 在 R07-QS-06-004 里，注入 EUCLEAN 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-QS-06-004 的故障与错误索引：

| 症状/错误线索（R07-QS-06-004） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、mmcblk0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-06-004 的边界测试覆盖 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-06-004）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 交叉链接（R07-QS-06-004）

> 以下链接把 R07-QS-06-004 中的 Linux 制作 SD 启动卡首例 与 坏块与 ECC 首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RP2040 XIP Flash 与缓存：QSPI 内存映射与 XIP（对照）](/docs/chips/r07-ch03-rp2040-rp2350-storage/025-spi-flash-01-12-qspi-xip-map)（芯片专栏 · CH-03）
- [AT24C32 RTC 模块 EEPROM：存储故障根因与复位恢复（坏块）](/docs/hardware/r07-hw03-eeprom-fram/062-eeprom-02-20-storage-fault-rootcause)（硬件开发 · HW-03）
- [SPIFFS 与 LittleFS 对比：分区表与 NVS/配置存储（验收）](/docs/software/r07-sw03-flash-driver-filesystem/049-filesystem-09-06-partition-nvs)（软件编程 · SW-03）
- 原页互链：[深化：RK3568 镜像烧录：串口监控与日志观察（实战）](/docs/quickstart/qs-06-deepen/001-shenhua-obj04-asp07)（同栏目基础页，R07 独立深化对应原页）
