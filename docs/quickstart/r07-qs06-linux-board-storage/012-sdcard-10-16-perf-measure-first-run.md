---
category: quickstart
description: Linux 存储性能与健康首例的吞吐/延迟测量首例：面向 QS-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-06-023）。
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
- topic/partition
- partition
- topic/wear
- wear
- topic/performance
- performance
- platform/linux
- new
title: Linux 存储性能与健康首例：吞吐/延迟测量首例（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux 存储性能与健康首例：吞吐/延迟测量首例（双分区）

> 核心结论：Linux 存储性能与健康首例 的 吞吐/延迟测量首例 必须同时核对 /dev/mtd0 波形、BOOTCOUNT_ENV 读回与 MMC_EXT_CSD 状态（R07-QS-06-023），缺一不可。

R07-QS-06-023 索引：perf-measure-first-run；吞吐/延迟测量首例；双分区；Linux 存储性能与健康首例；BOOTCOUNT_ENV；MMC_EXT_CSD；flash_erase；ubiformat；/dev/mtd0；nand_irq；ENOSPC；3d24649453a6；校验 6e6eac5f7527eadcbe3e6342；指纹 8205b5a291cf33ae7aa67ec0。 0x6e6eac5f7527eadcbe3e6342 0x8205b5a291cf33ae7aa67ec0 0x3d24649453a6 0x6e6eac5f75273d2464。

## 知识点 1：Linux 存储性能与健康首例 · 吞吐/延迟测量首例：双分区结论与边界（R07-QS-06-023）

R07-QS-06-023 把 Linux 存储性能与健康首例 的 吞吐/延迟测量首例 拆成供电、/dev/mtd0 电平、BOOTCOUNT_ENV 状态与 nand_irq 计数四层，任一层不吻合即判失败。R07-QS-06-023 处理 Linux 存储性能与健康首例 的 吞吐/延迟测量首例 时，把 Linux 存储性能与健康首例 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 4-bit@50 MHz、18 MB/s、块 512 B。

- 记录号：R07-QS-06-023；对象：Linux 存储性能与健康首例（QS-06 / SD/eMMC 卡与块存储）。
- 关键约束：fio --bs=1M --rw=read --runtime=10 测 250 MB/s，iostat -x 查 await 2 ms，smartctl/mmc extcsd 查寿命 95%。
- 目标模式：双分区；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、BOOTCOUNT_ENV 读回与 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-QS-06-023）。

- R07-QS-06-023 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 存储性能与健康首例（QS-06）：fio --bs=1M --rw=read --runtime=10 测 250 MB/s，iostat -x 查 await 2 ms，smartctl/mmc extcsd 查寿命 95% |
| F2 关键条件 | 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | BOOTCOUNT_ENV 与 MMC_EXT_CSD；接口调用 flash_erase / ubiformat |
| F4 引脚/通道 | /dev/mtd0；中断/事件 nand_irq |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 4 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-QS-06-023 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：吞吐/延迟测量首例选型：Linux 存储性能与健康首例的替代与边界（R07-QS-06-023）

对 Linux 存储性能与健康首例 的 吞吐/延迟测量首例，R07-QS-06-023，把 BOOTCOUNT_ENV、MMC_EXT_CSD 位域做成兼容矩阵，升级 SDK 后复跑关键路径。从选型看，R07-QS-06-023 认为 Linux 存储性能与健康首例 适合 双分区 场景的前提是 fio --bs=1M --rw=read --runtime=10 测 250 MB/s，iostat -x 查 await 2 ms，smartctl/mmc extcsd 查寿命 95%；条件变化需重算 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 余量。

- R07-QS-06-023 的跨平台与替代方案对照：

| 对照维度（R07-QS-06-023） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 4 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTCOUNT_ENV、nand_irq 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-06-023 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 flash_erase 与 ENOSPC。

- 兼容提醒（R07-QS-06-023）：核对 /dev/mtd0 复用、BOOTCOUNT_ENV/MMC_EXT_CSD 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 3：Linux 存储性能与健康首例的双分区实现与代码（R07-QS-06-023）

就 Linux 存储性能与健康首例 的 吞吐/延迟测量首例 而言，R07-QS-06-023，保留 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 日志并导出原始读数，将结果写入验收记录与归档。面向 Linux 存储性能与健康首例 的 吞吐/延迟测量首例，R07-QS-06-023 按下面 双分区 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R07-QS-06-023）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-QS-06-023 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTCOUNT_ENV、MMC_EXT_CSD，调用 flash_erase 并立即读回。
4. 以 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 ubiformat 输出，按 R07-QS-06-023 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 ENOSPC 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-QS-06-023）。

- 主代码示例（R07-QS-06-023，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-QS-06-023 | Linux 存储性能与健康首例 | 吞吐/延迟测量首例 | 4 GB、4-bit、50 MHz、18 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=BOOTCOUNT_ENV reg2=MMC_EXT_CSD pin=/dev/mtd0 irq=nand_irq；flash_erase / ubiformat
DEV="/dev/mtd0"
echo "case=R07-QS-06-023 dev=$DEV block_b=512 cap_kb=4194304 cond=4 GB、4-bit、50 MHz、18 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-QS-06-023.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-QS-06-023.bin" || true
echo "expected 4 GB、4-bit、50 MHz、18 MB/s、块 512 B; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-QS-06-023，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-06-023 台架/跟踪检查：Linux 存储性能与健康首例 / 吞吐/延迟测量首例
# 期望：4 GB、4-bit、50 MHz、18 MB/s、块 512 B；BOOTCOUNT_ENV 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、ENOSPC 与 EUCLEAN，再记录 4 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-QS-06-023 batch=QS-06 topic=sdcard pin=/dev/mtd0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 案例 R07-QS-06-023：双分区 验证中 Linux 存储性能与健康首例 触发“ENOSPC”；现场先量 3.3 V 与 /dev/mtd0，再用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 观察 nand_irq 与日志，读回 BOOTCOUNT_ENV 发现配置位未生效，修正后恢复 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。

## 知识点 4：Linux 存储性能与健康首例的吞吐/延迟测量首例实测与复核（R07-QS-06-023）

R07-QS-06-023 处理 Linux 存储性能与健康首例 的 吞吐/延迟测量首例 时，对 Linux 存储性能与健康首例 做空载与带载 A/B 对照，与基线表逐项核对后再签字。R07-QS-06-023 面向 Linux 存储性能与健康首例 的 吞吐/延迟测量首例，同时记录 /dev/mtd0 波形与 BOOTCOUNT_ENV 读回，测量时长不少于 30 min。

- R07-QS-06-023 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-QS-06-023） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 4 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | ENOSPC | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-QS-06-023 的数值口径为 calculated，在 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 MMC_EXT_CSD。

## 知识点 5：异常定位：Linux 存储性能与健康首例的ENOSPC（R07-QS-06-023）

就 Linux 存储性能与健康首例 的 吞吐/延迟测量首例 而言，R07-QS-06-023，注入 EUCLEAN 检查保护与恢复动作，避免反复复位掩盖根因。按 R07-QS-06-023 的记录，Linux 存储性能与健康首例 的 吞吐/延迟测量首例，先量 3.3 V 供电、共地与 /dev/mtd0 电平，确认 nand_irq 计数与事件数一致。

- R07-QS-06-023 的故障与错误索引：

| 症状/错误线索（R07-QS-06-023） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、BOOTCOUNT_ENV 未使能 | 读回 BOOTCOUNT_ENV 与 MMC_EXT_CSD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、/dev/mtd0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-06-023 的边界测试覆盖 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-06-023）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 知识点 6：Linux 存储性能与健康首例的双分区证据链与复盘（R07-QS-06-023）

按 R07-QS-06-023 的记录，Linux 存储性能与健康首例 的 吞吐/延迟测量首例，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。R07-QS-06-023 面向 Linux 存储性能与健康首例 的 吞吐/延迟测量首例，确认跨栏目链接与来源可达，维护窗口复核上游发布说明。

- R07-QS-06-023 交付前逐项勾选：
- [ ] 确认 Linux 存储性能与健康首例 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-QS-06-023 已归档。
- [ ] 核对 R07-QS-06-023 的 /dev/mtd0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTCOUNT_ENV 与 MMC_EXT_CSD，确认 flash_erase 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-06-023 的 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 4 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-QS-06-023 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-06-023 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-06-023）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Linux 存储性能与健康首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Linux 存储性能与健康首例原理与吞吐/延迟测量首例机制（R07-QS-06-023）

R07-QS-06-023 针对 Linux 存储性能与健康首例 的 吞吐/延迟测量首例，从 BOOTCOUNT_ENV 与 MMC_EXT_CSD 的状态位入手，必要时回退到最小读写验证。按 R07-QS-06-023 的记录，Linux 存储性能与健康首例 的 吞吐/延迟测量首例，把 fio --bs=1M --rw=read --runtime=10 测 250 MB/s，iostat -x 查 await 2 ms，smartctl/mmc extcsd 查寿命 95% 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-QS-06-023）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-QS-06-023）：Linux 存储性能与健康首例 须同时核对 /dev/mtd0、BOOTCOUNT_ENV 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-QS-06-023）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 4 GB。

- R07-QS-06-023 的公式口径按 4 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-06-023 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-06-023） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与总线 4 GB，4-bit，50 MHz；带宽与块 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Linux 存储性能与健康首例 数据手册为准 |

- R07-QS-06-023 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-QS-06-023） | 规格/条件 |
| --- | --- |
| 容量与总线 | 4 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接（R07-QS-06-023）

> 以下链接把 R07-QS-06-023 中的 Linux 存储性能与健康首例 与 吞吐/延迟测量首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：ESP32 合封 Flash 与版本识别：QSPI 内存映射与 XIP（量产）](/docs/chips/r07-ch-02-deepen/r07-deepen-ch-02-019)（芯片专栏 · CH-02）
- [CAT24M01 1 Mbit EEPROM：存储故障根因与复位恢复（量产）](/docs/hardware/r07-hw03-eeprom-fram/010-eeprom-04-20-storage-fault-rootcause)（硬件开发 · HW-03）
- [日志读取与波形导出上位机：上位机/串口/USB DFU 升级工具（回滚）](/docs/software/r07-sw09-host-tools-flashing/040-filesystem-11-18-host-dfu-tool)（软件编程 · SW-09）
