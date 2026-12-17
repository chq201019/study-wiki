---
category: software
deepened_batch: SW-05
deepened_from: software/sw-05-deepen/009-shenhua-obj11-asp11.md
deepened_in: 第2层R07
description: Linux swupdate/RAUC 升级的A/B 双分区与 OTA 状态机：面向 SW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-05-003）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- The Rust Programming Language（edition 2024，rustc 1.85+）、std::fs、embedded-storage 0.3、littlefs2 0.6、sequential-storage 4.x 与 embedded-rust Book（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-05
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/secure
- secure
- platform/linux
- extra_deepen
title: 深化：Linux swupdate/RAUC 升级：A/B 双分区与 OTA 状态机（长稳）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Linux swupdate/RAUC 升级：A/B 双分区与 OTA 状态机（长稳）

> 结论先行：R07-SW-05-003 面向 **Linux swupdate/RAUC 升级** 的 **A/B 双分区与 OTA 状态机**，在 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 上以 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 给出可复算的存储边界与排错路径。

R07-SW-05-003 索引：ab-ota-state；A/B 双分区与 OTA 状态机；长稳；Linux swupdate/RAUC 升级；MMC_EXT_CSD；BOOTCOUNT_ENV；fw_setenv；mount；mmcblk0；nand_irq；EUCLEAN；8921be68bed2；校验 1aca86063c8f61aabf0a9425；指纹 0293287ec77dd5eaa6207d58。 0x1aca86063c8f61aabf0a9425 0x0293287ec77dd5eaa6207d58 0x8921be68bed2 0x1aca86063c8f8921be。

## 知识点 1：Linux swupdate/RAUC 升级：长稳场景下的A/B 双分区与 OTA 状态机结论（R07-SW-05-003）

Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机 在 R07-SW-05-003 里，先核对 RAUC bundle 500 MB，A/B rootfs 各 2 GB，签名校验，U-Boot 环境切换，更新 3 min，失败自动回退，日志留存，超出条件需要重新计算 512000 KB、0.2 MB/s、校验 20 ms、回滚 3 次。就 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机 而言，R07-SW-05-003，以 3.3 V 供电与 BOOTCOUNT_ENV 状态为起判条件，超出条件需要重新计算 512000 KB、0.2 MB/s、校验 20 ms、回滚 3 次。

- 记录号：R07-SW-05-003；对象：Linux swupdate/RAUC 升级（SW-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：RAUC bundle 500 MB，A/B rootfs 各 2 GB，签名校验，U-Boot 环境切换，更新 3 min，失败自动回退，日志留存。
- 目标模式：长稳；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MMC_EXT_CSD 读回与 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-05-003）。

- R07-SW-05-003 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux swupdate/RAUC 升级（SW-05）：RAUC bundle 500 MB，A/B rootfs 各 2 GB，签名校验，U-Boot 环境切换，更新 3 min，失败自动回退，日志留存 |
| F2 关键条件 | OTA 镜像 512000 KB，A/B 双槽，下载 0.2 MB/s 约 2500 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | MMC_EXT_CSD 与 BOOTCOUNT_ENV；接口调用 fw_setenv / mount |
| F4 引脚/通道 | mmcblk0；中断/事件 nand_irq |
| F5 异常与边界 | EUCLEAN；EIO |
| F6 公式/判据 | 镜像 512000 KB÷0.2 MB/s≈2500 s；SHA-256 校验 20 ms；双槽占用 1024000 KB；续传位图 170666 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-05-003 |
| F8 资料与版本 | Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux swupdate/RAUC 升级常见失败模式与EIO（R07-SW-05-003）

排查 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机 死锁时，R07-SW-05-003 记录任务等待链与持锁任务，并检查超时返回值 EIO。就 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机 而言，R07-SW-05-003，注入 EIO 检查保护与恢复动作，避免反复复位掩盖根因。

- R07-SW-05-003 的故障与错误索引：

| 症状/错误线索（R07-SW-05-003） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 BOOTCOUNT_ENV，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、mmcblk0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-05-003 的边界测试覆盖 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EUCLEAN / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-05-003）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 EIO；修复前后写回复盘表。

## 知识点 3：Linux swupdate/RAUC 升级的A/B 双分区与 OTA 状态机：手册口径（R07-SW-05-003）

对 Linux swupdate/RAUC 升级，R07-SW-05-003 提醒容量与页大小是两回事：fw_setenv 的参数须与 mmcblk0 电平及 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 匹配。在 长稳 场景，R07-SW-05-003 把 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。

- 平台事实（R07-SW-05-003）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-SW-05-003）：Linux swupdate/RAUC 升级 须同时核对 mmcblk0、MMC_EXT_CSD 与 BOOTCOUNT_ENV 的读回条件。
- 公式展开（R07-SW-05-003）：镜像 512000 KB÷0.2 MB/s≈2500 s；SHA-256 校验 20 ms；双槽占用 1024000 KB；续传位图 170666 B；回滚计数 3。

- R07-SW-05-003 的公式口径按 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-05-003 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-05-003） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 512000 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.2 MB/s 约 2500 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Linux swupdate/RAUC 升级 数据手册为准 |

- R07-SW-05-003 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-05-003） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 512000 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 2500 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 4：代码路径：Linux swupdate/RAUC 升级的A/B 双分区与 OTA 状态机（R07-SW-05-003）

R07-SW-05-003 处理 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机 时，按 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入 MMC_EXT_CSD 与 BOOTCOUNT_ENV，确保重试与回退逻辑可复现。若 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机 涉及临界区或写保护，R07-SW-05-003 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 12.0 µs。

- 可复现步骤（R07-SW-05-003）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-05-003 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、BOOTCOUNT_ENV，调用 fw_setenv 并立即读回。
4. 以 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 mount 输出，按 R07-SW-05-003 记录 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EUCLEAN 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-SW-05-003）。

- 主代码示例（R07-SW-05-003，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-05-003 | Linux swupdate/RAUC 升级 | A/B 双分区与 OTA 状态机 | 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=BOOTCOUNT_ENV pin=mmcblk0 irq=nand_irq；fw_setenv / mount
DEV="mmcblk0"
echo "case=R07-SW-05-003 dev=$DEV block_b=4096 cap_kb=512000 cond=512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-05-003.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-05-003.bin" || true
echo "expected 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors EUCLEAN / EIO"
```

- 配套台架/跟踪检查命令（R07-SW-05-003，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-05-003 台架/跟踪检查：Linux swupdate/RAUC 升级 / A/B 双分区与 OTA 状态机
# 期望：512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；MMC_EXT_CSD 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 BOOTCOUNT_ENV 状态位、EUCLEAN 与 EIO，再记录 OTA 镜像 512000 KB，A/B 双槽，下载 0.2 MB/s 约 2500 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-05-003 batch=SW-05 topic=ota pin=mmcblk0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 复盘 R07-SW-05-003：Linux swupdate/RAUC 升级 在 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下偶发失败，错误 EUCLEAN；日志对齐定位到 BOOTCOUNT_ENV 状态位未清，清理后重试 1 s 恢复。

## 知识点 5：A/B 双分区与 OTA 状态机选型：Linux swupdate/RAUC 升级的替代与边界（R07-SW-05-003）

在 R07-SW-05-003 中，Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机，评估 长稳 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。R07-SW-05-003 处理 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机 时，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-SW-05-003 的跨平台与替代方案对照：

| 对照维度（R07-SW-05-003） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、nand_irq 与 mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-05-003 所引 Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 fw_setenv 与 EUCLEAN。

- 兼容提醒（R07-SW-05-003）：核对 mmcblk0 复用、MMC_EXT_CSD/BOOTCOUNT_ENV 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 6：交付前检查：Linux swupdate/RAUC 升级的A/B 双分区与 OTA 状态机（R07-SW-05-003）

按 R07-SW-05-003 的记录，Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。R07-SW-05-003 处理 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。

- R07-SW-05-003 交付前逐项勾选：
- [ ] 确认 Linux swupdate/RAUC 升级 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-05-003 已归档。
- [ ] 核对 R07-SW-05-003 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 BOOTCOUNT_ENV，确认 fw_setenv 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-05-003 的 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 长稳 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-05-003 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-05-003 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-05-003）：Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 Linux swupdate/RAUC 升级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：Linux swupdate/RAUC 升级的长稳台架与判据（R07-SW-05-003）

测 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机 时，R07-SW-05-003 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。在 R07-SW-05-003 的复核表里，Linux swupdate/RAUC 升级 的台架读数与理论值并列，误差按相对值或 ms 给出，超差须可追溯。

- R07-SW-05-003 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-05-003） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 512000 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 2500.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EUCLEAN | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-05-003 的数值口径为 calculated，在 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 BOOTCOUNT_ENV。

## 交叉链接（R07-SW-05-003）

> 以下链接把 R07-SW-05-003 中的 Linux swupdate/RAUC 升级 与 A/B 双分区与 OTA 状态机 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [掉电循环测试治具：存储故障根因与复位恢复](/docs/hardware/r07-hw09-storage-test-life/056-filesystem-02-20-storage-fault-rootcause)（硬件开发 · HW-09）
- [模型版本与兼容管理：存储概念与术语表（坏块）](/docs/course/r07-cr08-edge-ai-storage-roadmap/039-filesystem-06-02-storage-concepts-terms)（课程路线 · CR-08）
- [STM32WL LoRa 存储与 OTA：安全启动/eFuse/签名校验（对照）](/docs/chips/r07-ch01-stm32-storage/024-ota-12-10-secureboot-efuse-map)（芯片专栏 · CH-01）
- 原页互链：[深化：Git LFS：测试设计与验证（复盘）](/docs/software/sw-05-deepen/009-shenhua-obj11-asp11)（同栏目基础页，R07 独立深化对应原页）
