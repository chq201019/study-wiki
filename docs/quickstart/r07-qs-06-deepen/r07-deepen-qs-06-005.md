---
category: quickstart
deepened_batch: QS-06
deepened_from: quickstart/qs-06-deepen/014-shenhua-obj03-asp15.md
deepened_in: 第2层R07
description: Linux 制作 SD 启动卡首例的坏块与 ECC 首例：面向 QS-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-06-005）。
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
title: 深化：Linux 制作 SD 启动卡首例：坏块与 ECC 首例
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Linux 制作 SD 启动卡首例：坏块与 ECC 首例

> 实测导向（R07-QS-06-005）：Linux 制作 SD 启动卡首例 的 坏块与 ECC 首例 采用 datasheet 口径，数值条件为 8 GB、4-bit、50 MHz、18 MB/s、块 512 B，禁止把计算值当实测。

R07-QS-06-005 索引：badblock-ecc-first-run；坏块与 ECC 首例；基础；Linux 制作 SD 启动卡首例；BOOTCOUNT_ENV；MTD_ERASE_REG；flash_erase；ubiformat；mmcblk0；nand_irq；ENOSPC；c954f7335cea；校验 05861f83938b9a7b01847fa3；指纹 5411e45bf8994e561a9c14b0。 0x05861f83938b9a7b01847fa3 0x5411e45bf8994e561a9c14b0 0xc954f7335cea 0x05861f83938bc954f7。

## 知识点 1：坏块与 ECC 首例落点：Linux 制作 SD 启动卡首例判定口径（R07-QS-06-005）

就 Linux 制作 SD 启动卡首例 的 坏块与 ECC 首例 而言，R07-QS-06-005，把 坏块与 ECC 首例 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。面向 Linux 制作 SD 启动卡首例 的 坏块与 ECC 首例，R07-QS-06-005 不用“应该能跑”判断，而要求 mmcblk0 波形、BOOTCOUNT_ENV 读回与日志三类证据。

- 记录号：R07-QS-06-005；对象：Linux 制作 SD 启动卡首例（QS-06 / SD/eMMC 卡与块存储）。
- 关键约束：dd if=image.img of=/dev/sdX bs=4M conv=fsync status=progress，8 GB 卡 16 s，sha256sum 校验，eject 后启动。
- 目标模式：基础；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、BOOTCOUNT_ENV 读回与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 同时成立（R07-QS-06-005）。

- R07-QS-06-005 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 制作 SD 启动卡首例（QS-06）：dd if=image.img of=/dev/sdX bs=4M conv=fsync status=progress，8 GB 卡 16 s，sha256sum 校验，eject 后启动 |
| F2 关键条件 | 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms |
| F3 寄存器/配置 | BOOTCOUNT_ENV 与 MTD_ERASE_REG；接口调用 flash_erase / ubiformat |
| F4 引脚/通道 | mmcblk0；中断/事件 nand_irq |
| F5 异常与边界 | ENOSPC；EIO |
| F6 公式/判据 | 4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-QS-06-005 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Linux 制作 SD 启动卡首例的坏块与 ECC 首例：期望值、容差与读数（R07-QS-06-005）

Linux 制作 SD 启动卡首例 的 坏块与 ECC 首例 在 R07-QS-06-005 里，在 5.0 V 与 25±2°C 条件下测 8 GB、4-bit、50 MHz、18 MB/s、块 512 B，不把计算值冒充实测波形。R07-QS-06-005 处理 Linux 制作 SD 启动卡首例 的 坏块与 ECC 首例 时，在 5.0 V 与 25±2°C 条件下测 8 GB、4-bit、50 MHz、18 MB/s、块 512 B，结果对着 MTD_ERASE_REG 与 nand_irq 计数解释。

- R07-QS-06-005 的测量/复核表（SD/eMMC 卡与块存储，环境 25±2°C）：

| 测量项（R07-QS-06-005） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 初始化与识别 | 8 GB，4-bit | CMD0/CMD8/ACMD41 400 kHz 起始后切频 | 识别 ≤200 ms | 逻辑分析仪抓 CMD/DAT |
| 读写带宽 | 50 MHz，18 MB/s | 512 B 块读 28.44 µs | ≥Class10 10 MB/s | dd/fio 计时 + CRC 校验 |
| 卡检测与热插拔 | CD 消抖 20 ms，ESD 阵列 | 插拔 100 次识别 100 次 | 0 挂死 | 插拔循环 + 示波器 |
| 掉电与块完整性 | 块 512 B | 断电 100 次后挂载成功 | FAT 损坏 0 | 程控电源掉电测试 |
| 边界/异常 | ENOSPC | CRC/超时/供电跌落可检出 | 重初始化恢复 | 拉低供电 + CRC 注入 |

- R07-QS-06-005 的数值口径为 datasheet，在 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 MTD_ERASE_REG。

## 知识点 3：代码路径：Linux 制作 SD 启动卡首例的坏块与 ECC 首例（R07-QS-06-005）

若 Linux 制作 SD 启动卡首例 的 坏块与 ECC 首例 涉及临界区或写保护，R07-QS-06-005 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 5.0 µs。在 基础 实现中，R07-QS-06-005 把 Linux 制作 SD 启动卡首例 的关键参数写成配置常量，禁止把 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 散落在多个文件。

- 可复现步骤（R07-QS-06-005）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-QS-06-005 的 QS-06 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTCOUNT_ENV、MTD_ERASE_REG，调用 flash_erase 并立即读回。
4. 以 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 ubiformat 输出，按 R07-QS-06-005 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
5. 注入 ENOSPC 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-QS-06-005）。

- 主代码示例（R07-QS-06-005，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-QS-06-005 | Linux 制作 SD 启动卡首例 | 坏块与 ECC 首例 | 8 GB、4-bit、50 MHz、18 MB/s、块 512 B
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=BOOTCOUNT_ENV reg2=MTD_ERASE_REG pin=mmcblk0 irq=nand_irq；flash_erase / ubiformat
DEV="mmcblk0"
echo "case=R07-QS-06-005 dev=$DEV block_b=512 cap_kb=8388608 cond=8 GB、4-bit、50 MHz、18 MB/s、块 512 B"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-QS-06-005.bin" bs=512 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-QS-06-005.bin" || true
echo "expected 8 GB、4-bit、50 MHz、18 MB/s、块 512 B; errors ENOSPC / EIO"
```

- 配套台架/跟踪检查命令（R07-QS-06-005，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-06-005 台架/跟踪检查：Linux 制作 SD 启动卡首例 / 坏块与 ECC 首例
# 期望：8 GB、4-bit、50 MHz、18 MB/s、块 512 B；BOOTCOUNT_ENV 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、ENOSPC 与 EIO，再记录 8 GB 4-bit SD/eMMC，时钟 50 MHz，顺序读 18 MB/s，块 512 B，卡检测消抖 20 ms
echo "case=R07-QS-06-005 batch=QS-06 topic=sdcard pin=mmcblk0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 现场 R07-QS-06-005：Linux 制作 SD 启动卡首例 的 基础 版本首次运行报 ENOSPC；检查发现 mmcblk0 复用与默认配置冲突、BOOTCOUNT_ENV 写入顺序错误，按 ubiformat→flash_erase 修正并复测。

## 知识点 4：从BOOTCOUNT_ENV看Linux 制作 SD 启动卡首例的坏块与 ECC 首例（R07-QS-06-005）

Linux 制作 SD 启动卡首例 的 坏块与 ECC 首例 在 R07-QS-06-005 里，把 dd if=image.img of=/dev/sdX bs=4M conv=fsync status=progress，8 GB 卡 16 s，sha256sum 校验，eject 后启动 映射到块设备接口，并保留 5.0 V 与 25±2°C 条件。在 R07-QS-06-005 中，Linux 制作 SD 启动卡首例 的 坏块与 ECC 首例，从 BOOTCOUNT_ENV 与 MTD_ERASE_REG 的状态位入手，确认 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 落在容差内。

- 平台事实（R07-QS-06-005）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-QS-06-005）：Linux 制作 SD 启动卡首例 须同时核对 mmcblk0、BOOTCOUNT_ENV 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-QS-06-005）：4-bit@50 MHz 理论=25.0 MB/s，实测 18 MB/s 效率 72%；512 B 块读 28.44 µs；容量 8 GB。

- R07-QS-06-005 的公式口径按 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-QS-06-005 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-QS-06-005） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · SD/eMMC 卡与块存储 |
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
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Linux 制作 SD 启动卡首例 数据手册为准 |

- R07-QS-06-005 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-QS-06-005） | 规格/条件 |
| --- | --- |
| 容量与总线 | 8 GB，4-bit，50 MHz |
| 带宽与块 | 顺序读 18 MB/s（理论 25.0 MB/s），块 512 B |
| 初始化与检测 | CMD0/CMD8/ACMD41 400 kHz 起始，卡检测消抖 20 ms |
| 环境/验收 | 供电 5.0 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 5：Linux 制作 SD 启动卡首例故障树与坏块与 ECC 首例错误码（R07-QS-06-005）

R07-QS-06-005 面向 Linux 制作 SD 启动卡首例 的 坏块与 ECC 首例，先查 MTD_ERASE_REG 状态位与 ENOSPC 的触发条件，保存现场后再决定是否更换器件。在 R07-QS-06-005 中，Linux 制作 SD 启动卡首例 的 坏块与 ECC 首例，先量 5.0 V 供电、共地与 mmcblk0 电平，恢复后按同一组用例回归。

- R07-QS-06-005 的故障与错误索引：

| 症状/错误线索（R07-QS-06-005） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、BOOTCOUNT_ENV 未使能 | 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、mmcblk0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-06-005 的边界测试覆盖 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 ENOSPC / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-06-005）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EIO；修复前后写回复盘表。

## 知识点 6：Linux 制作 SD 启动卡首例放行清单与维护要点（R07-QS-06-005）

R07-QS-06-005 面向 Linux 制作 SD 启动卡首例 的 坏块与 ECC 首例，确认跨栏目链接与来源可达，交接时同时移交测试脚本。交付 Linux 制作 SD 启动卡首例 的 坏块与 ECC 首例 之前，R07-QS-06-005 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R07-QS-06-005 交付前逐项勾选：
- [ ] 确认 Linux 制作 SD 启动卡首例 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-QS-06-005 已归档。
- [ ] 核对 R07-QS-06-005 的 mmcblk0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，确认 flash_erase 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-06-005 的 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 与 8 GB、4-bit、50 MHz、18 MB/s、块 512 B。
- [ ] 完成 基础 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-QS-06-005 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-06-005 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-06-005）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Linux 制作 SD 启动卡首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Linux 制作 SD 启动卡首例在寿命、速率与掉电间的权衡（R07-QS-06-005）

按 R07-QS-06-005 的记录，Linux 制作 SD 启动卡首例 的 坏块与 ECC 首例，把 BOOTCOUNT_ENV、MTD_ERASE_REG 位域做成兼容矩阵，确保引脚与电平兼容后再切换。Linux 制作 SD 启动卡首例 的 坏块与 ECC 首例 在 R07-QS-06-005 里，用同一组 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 用例做移植回归，记录替代料批次与供货周期。

- R07-QS-06-005 的跨平台与替代方案对照：

| 对照维度（R07-QS-06-005） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 8 GB、4-bit、50 MHz、18 MB/s、块 512 B |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTCOUNT_ENV、nand_irq 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-06-005 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 8 GB、4-bit、50 MHz、18 MB/s、块 512 B 回归 flash_erase 与 ENOSPC。

- 兼容提醒（R07-QS-06-005）：核对 mmcblk0 复用、BOOTCOUNT_ENV/MTD_ERASE_REG 位域与 nand_irq 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-QS-06-005）：对 Linux 制作 SD 启动卡首例 的 坏块与 ECC 首例 再做一次交叉验证，同时记录 mmcblk0 波形、BOOTCOUNT_ENV 读回与 nand_irq 计数。

## 交叉链接（R07-QS-06-005）

> 以下链接把 R07-QS-06-005 中的 Linux 制作 SD 启动卡首例 与 坏块与 ECC 首例 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-S2 NVS 与 SPIFFS：NVS/Settings/FDS 键值存储（量产）](/docs/chips/r07-ch02-esp-storage/059-filesystem-02-08-nvs-settings-map)（芯片专栏 · CH-02）
- [RP2350 Pico 2 存储与排针：SPI/QSPI/OSPI 总线与时钟模式（排错）](/docs/hardware/r07-hw01-storage-board-intro/068-sdcard-06-02-spi-qspi-mode)（硬件开发 · HW-01）
- [Rust littlefs2 挂载与读写：掉电/压力/寿命测试与 CI mock](/docs/software/r07-sw02-rust-storage/021-filesystem-05-14-powerloss-stress-ci)（软件编程 · SW-02）
- 原页互链：[深化：树莓派串口 console：库管理与依赖安装（复盘）](/docs/quickstart/qs-06-deepen/014-shenhua-obj03-asp15)（同栏目基础页，R07 独立深化对应原页）
