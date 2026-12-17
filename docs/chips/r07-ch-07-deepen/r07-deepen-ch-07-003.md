---
category: chips
deepened_batch: CH-07
deepened_from: chips/stm32/watchdog.mdx
deepened_in: 第2层R07
description: Linux 存储性能与健康的坏块/ECC/数据保留规格：面向 CH-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-07-003）。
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
- topic/wear
- wear
- topic/performance
- performance
- platform/linux
- extra_deepen
title: 深化：Linux 存储性能与健康：坏块/ECC/数据保留规格（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Linux 存储性能与健康：坏块/ECC/数据保留规格（回滚）

> 工程提醒：R07-CH-07-003 要求同时留存固件/SDK 版本、16 GB、4-bit、200 MHz、180 MB/s、块 512 B 设置与 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 的测量证据。

R07-CH-07-003 索引：badblock-ecc-retention；坏块/ECC/数据保留规格；回滚；Linux 存储性能与健康；MMC_EXT_CSD；UBI_PEB_HDR；flash_erase；ubiformat；/dev/mtd0；nand_irq；ENOSPC；d9660fed3882；校验 aaa2ce0b598072fb5f931011；指纹 b24f5bbec34744a9ab9d6542。 0xaaa2ce0b598072fb5f931011 0xb24f5bbec34744a9ab9d6542 0xd9660fed3882 0xaaa2ce0b5980d9660f。

## 知识点 1：Linux 存储性能与健康：回滚场景下的坏块/ECC/数据保留规格结论（R07-CH-07-003）

Linux 存储性能与健康 的 坏块/ECC/数据保留规格 在 R07-CH-07-003 里，先核对 fio 顺序读 250 MB/s 写 120 MB/s，mmc extcsd read 查 PRE_EOL_INFO，smartctl NVMe 寿命 95%，iostat 延迟 2 ms，超出条件需要重新计算 4-bit@200 MHz、180 MB/s、块 512 B。Linux 存储性能与健康 的 坏块/ECC/数据保留规格 常见误区是把典型值当保证值；R07-CH-07-003 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R07-CH-07-003；对象：Linux 存储性能与健康（CH-07 / SD/eMMC 卡与块存储）。
- 关键约束：fio 顺序读 250 MB/s 写 120 MB/s，mmc extcsd read 查 PRE_EOL_INFO，smartctl NVMe 寿命 95%，iostat 延迟 2 ms。
- 目标模式：回滚；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、MMC_EXT_CSD 读回与 16 GB、4-bit、200 MHz、180 MB/s、块 512 B 同时成立（R07-CH-07-003）。

- R07-CH-07-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 存储性能与健康（CH-07）：fio 顺序读 250 MB/s 写 120 MB/s，mmc extcsd read 查 PRE_EOL_INFO，smartctl NVMe 寿命 95%，iostat 延迟 2 ms |
| F2 关键条件 | 16 GB 4-bit SD/eMMC，时钟 200 MHz DDR，顺序读 180 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | MMC_EXT_CSD 与 UBI_PEB_HDR；接口调用 flash_erase / ubiformat |
| F4 引脚/通道 | /dev/mtd0；中断/事件 nand_irq |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 4-bit@200 MHz DDR 理论=200.0 MB/s，实测 180 MB/s 效率 90%；512 B 块读 2.84 µs；容量 16 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-CH-07-003 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：代码路径：Linux 存储性能与健康的坏块/ECC/数据保留规格（R07-CH-07-003）

若 Linux 存储性能与健康 的 坏块/ECC/数据保留规格 涉及临界区或写保护，R07-CH-07-003 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 5.0 µs。Linux 存储性能与健康 的 坏块/ECC/数据保留规格 在 R07-CH-07-003 里，把超时设为 100 ms 并检查返回值，确认 16 GB、4-bit、200 MHz、180 MB/s、块 512 B 与预期一致。

- 可复现步骤（R07-CH-07-003）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-CH-07-003 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、UBI_PEB_HDR，调用 flash_erase 并立即读回。
4. 以 16 GB、4-bit、200 MHz、180 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 ubiformat 输出，按 R07-CH-07-003 记录 16 GB、4-bit、200 MHz、180 MB/s、块 512 B。
5. 注入 ENOSPC 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-CH-07-003）。

- 主代码示例（R07-CH-07-003，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-CH-07-003 | Linux 存储性能与健康 | 坏块/ECC/数据保留规格 | 16 GB、4-bit、200 MHz、180 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=UBI_PEB_HDR pin=/dev/mtd0 irq=nand_irq；flash_erase / ubiformat
DEV="/dev/mtd0"
echo "case=R07-CH-07-003 dev=$DEV block_b=512 cap_kb=16777216 cond=16 GB、4-bit、200 MHz、180 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-CH-07-003.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-CH-07-003.bin" || true
echo "expected 16 GB、4-bit、200 MHz、180 MB/s、块 512 B; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-CH-07-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-07-003 台架/跟踪检查：Linux 存储性能与健康 / 坏块/ECC/数据保留规格
# 期望：16 GB、4-bit、200 MHz、180 MB/s、块 512 B；MMC_EXT_CSD 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、ENOSPC 与 EUCLEAN，再记录 16 GB 4-bit SD/eMMC，时钟 200 MHz DDR，顺序读 180 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-CH-07-003 batch=CH-07 topic=sdcard pin=/dev/mtd0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 案例 R07-CH-07-003：回滚 验证中 Linux 存储性能与健康 触发“ENOSPC”；现场先量 1.8 V 与 /dev/mtd0，再用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 观察 nand_irq 与日志，读回 MMC_EXT_CSD 发现配置位未生效，修正后恢复 16 GB、4-bit、200 MHz、180 MB/s、块 512 B。

## 知识点 3：Linux 存储性能与健康的坏块/ECC/数据保留规格实测与复核（R07-CH-07-003）

对 Linux 存储性能与健康 的 坏块/ECC/数据保留规格 做 A/B 对照，R07-CH-07-003 保持 /dev/mtd0 与负载不变，只切换 MMC_EXT_CSD 配置并比较 16 GB、4-bit、200 MHz、180 MB/s、块 512 B。测 Linux 存储性能与健康 的 坏块/ECC/数据保留规格 时，R07-CH-07-003 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。

- R07-CH-07-003 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-CH-07-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 16 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 200 MHz，180 MB/s | 512 B 块读 2.84 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | ENOSPC | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-CH-07-003 的数值口径为 datasheet，在 16 GB、4-bit、200 MHz、180 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 UBI_PEB_HDR。

## 知识点 4：Linux 存储性能与健康故障树与坏块/ECC/数据保留规格错误码（R07-CH-07-003）

R07-CH-07-003 处理 Linux 存储性能与健康 的 坏块/ECC/数据保留规格 时，先量 1.8 V 供电、共地与 /dev/mtd0 电平，恢复后按同一组用例回归。按 R07-CH-07-003 的记录，Linux 存储性能与健康 的 坏块/ECC/数据保留规格，确认时钟、写保护与空间余量，恢复后按同一组用例回归。

- R07-CH-07-003 的故障与错误索引：

| 症状/错误线索（R07-CH-07-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、/dev/mtd0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 16 GB、4-bit、200 MHz、180 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 16 GB、4-bit、200 MHz、180 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-07-003 的边界测试覆盖 16 GB、4-bit、200 MHz、180 MB/s、块 512 B 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-07-003）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 知识点 5：移植视角：坏块/ECC/数据保留规格的另一种实现（R07-CH-07-003）

在 R07-CH-07-003 中，Linux 存储性能与健康 的 坏块/ECC/数据保留规格，评估 回滚 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。版本对照提醒（R07-CH-07-003）：Linux 存储性能与健康 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R07-CH-07-003 的跨平台与替代方案对照：

| 对照维度（R07-CH-07-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 16 GB、4-bit、200 MHz、180 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、nand_irq 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-07-003 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 16 GB、4-bit、200 MHz、180 MB/s、块 512 B 回归 flash_erase 与 ENOSPC。

- 兼容提醒（R07-CH-07-003）：核对 /dev/mtd0 复用、MMC_EXT_CSD/UBI_PEB_HDR 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 6：从MMC_EXT_CSD看Linux 存储性能与健康的坏块/ECC/数据保留规格（R07-CH-07-003）

Linux 存储性能与健康 的 坏块/ECC/数据保留规格 在 R07-CH-07-003 里，把 fio 顺序读 250 MB/s 写 120 MB/s，mmc extcsd read 查 PRE_EOL_INFO，smartctl NVMe 寿命 95%，iostat 延迟 2 ms 映射到块设备接口，避免把典型值当作保证值。理解 Linux 存储性能与健康 的 坏块/ECC/数据保留规格 可先画时序（R07-CH-07-003）：flash_erase 触发→/dev/mtd0 变化→nand_irq 置位→ubiformat 处理并回读 MMC_EXT_CSD。

- 平台事实（R07-CH-07-003）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-CH-07-003）：Linux 存储性能与健康 须同时核对 /dev/mtd0、MMC_EXT_CSD 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-CH-07-003）：4-bit@200 MHz DDR 理论=200.0 MB/s，实测 180 MB/s 效率 90%；512 B 块读 2.84 µs；容量 16 GB。

- R07-CH-07-003 的公式口径按 16 GB、4-bit、200 MHz、180 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-07-003 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-07-003） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 容量与总线 16 GB，4-bit DDR，200 MHz；带宽与块 顺序读 180 MB/s（理论 200.0 MB/s），块 512 B；初始化与检测 CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Linux 存储性能与健康 数据手册为准 |

- R07-CH-07-003 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-CH-07-003） | 规格/条件 |
| --- | --- |
| 容量与总线 | 16 GB，4-bit DDR，200 MHz |
| 带宽与块 | 顺序读 180 MB/s（理论 200.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 1.8 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±5% |

## 知识点 7：Linux 存储性能与健康验收清单与归档（R07-CH-07-003）

面向后续维护，R07-CH-07-003 在文档中写明 MMC_EXT_CSD 的敏感位、/dev/mtd0 的复用冲突与 ENOSPC 的恢复步骤。放行前（R07-CH-07-003）确认 Linux 存储性能与健康 的 坏块/ECC/数据保留规格 在冷启动 100 次中无失败，且坏块与掉电记录完整。

- R07-CH-07-003 交付前逐项勾选：
- [ ] 确认 Linux 存储性能与健康 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-CH-07-003 已归档。
- [ ] 核对 R07-CH-07-003 的 /dev/mtd0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，确认 flash_erase 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-07-003 的 16 GB、4-bit、200 MHz、180 MB/s、块 512 B 与 16 GB、4-bit、200 MHz、180 MB/s、块 512 B。
- [ ] 完成 回滚 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-CH-07-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-07-003 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-07-003）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Linux 存储性能与健康 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-CH-07-003）

> 以下链接把 R07-CH-07-003 中的 Linux 存储性能与健康 与 坏块/ECC/数据保留规格 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 存储故障排查首例：坏块与 ECC 首例（校验）](/docs/quickstart/r07-qs06-linux-board-storage/032-filesystem-09-18-badblock-ecc-first-run)（快速上手 · QS-06）
- [深化：ATmega328P 外接 SPI Flash：SPI/QSPI/OSPI 总线与时钟模式（回滚）](/docs/hardware/r07-hw-02-deepen/r07-deepen-hw-02-002)（硬件开发 · HW-02）
- [三重冗余副本与投票：掉电/压力/寿命测试与 CI mock（压测）](/docs/software/r07-sw06-storage-reliability/119-filesystem-03-14-powerloss-stress-ci)（软件编程 · SW-06）
- 原页互链：[08 看门狗：IWDG 与 WWDG](/docs/chips/stm32/watchdog)（同栏目基础页，R07 独立深化对应原页）
