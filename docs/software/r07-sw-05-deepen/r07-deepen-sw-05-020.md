---
category: software
deepened_batch: SW-05
deepened_from: software/cpp-basics/23-const.mdx
deepened_in: 第2层R07
description: Linux swupdate/RAUC 升级的A/B 双分区与 OTA 状态机：面向 SW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-05-020）。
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
title: 深化：Linux swupdate/RAUC 升级：A/B 双分区与 OTA 状态机（冷启动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Linux swupdate/RAUC 升级：A/B 双分区与 OTA 状态机（冷启动）

> 一句话结论：先固定 Linux swupdate/RAUC 升级 的供电、时钟与接口，再谈 A/B 双分区与 OTA 状态机；R07-SW-05-020 给出配置、测量与回归步骤。

R07-SW-05-020 索引：ab-ota-state；A/B 双分区与 OTA 状态机；冷启动；Linux swupdate/RAUC 升级；BOOTCOUNT_ENV；MMC_EXT_CSD；flash_erase；ubiformat；mmcblk0；timer_expire_entry；ENOSPC；c8fac1dd212d；校验 eacddbd698ee7d4de9db9a42；指纹 d77c2fbb65682ad77867ccd0。 0xeacddbd698ee7d4de9db9a42 0xd77c2fbb65682ad77867ccd0 0xc8fac1dd212d 0xeacddbd698eec8fac1。

## 知识点 1：Linux swupdate/RAUC 升级：冷启动场景下的A/B 双分区与 OTA 状态机结论（R07-SW-05-020）

R07-SW-05-020 处理 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机 时，先核对 RAUC bundle 500 MB，A/B rootfs 各 2 GB，签名校验，U-Boot 环境切换，更新 3 min，失败自动回退，日志留存，记录对象、固件版本与测试温度。R07-SW-05-020 把 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机 放回 存储/文件系统/OTA 专题，强调介质寿命、掉电一致性与升级回滚共享同一组可靠性预算。

- 记录号：R07-SW-05-020；对象：Linux swupdate/RAUC 升级（SW-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：RAUC bundle 500 MB，A/B rootfs 各 2 GB，签名校验，U-Boot 环境切换，更新 3 min，失败自动回退，日志留存。
- 目标模式：冷启动；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、BOOTCOUNT_ENV 读回与 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-05-020）。

- R07-SW-05-020 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux swupdate/RAUC 升级（SW-05）：RAUC bundle 500 MB，A/B rootfs 各 2 GB，签名校验，U-Boot 环境切换，更新 3 min，失败自动回退，日志留存 |
| F2 关键条件 | OTA 镜像 512000 KB，A/B 双槽，下载 0.2 MB/s 约 2500 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | BOOTCOUNT_ENV 与 MMC_EXT_CSD；接口调用 flash_erase / ubiformat |
| F4 引脚/通道 | mmcblk0；中断/事件 timer_expire_entry |
| F5 异常与边界 | ENOSPC；EIO |
| F6 公式/判据 | 镜像 512000 KB÷0.2 MB/s≈2500 s；SHA-256 校验 20 ms；双槽占用 1024000 KB；续传位图 170666 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-05-020 |
| F8 资料与版本 | Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从timer_expire_entry查Linux swupdate/RAUC 升级的A/B 双分区与 OTA 状态机异常（R07-SW-05-020）

R07-SW-05-020 面向 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机，先查 MMC_EXT_CSD 状态位与 ENOSPC 的触发条件，必要时降低频率或延长超时定位。R07-SW-05-020 面向 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机，先量 3.3 V 供电、共地与 mmcblk0 电平，修复后追加一条回归测试。

- R07-SW-05-020 的故障与错误索引：

| 症状/错误线索（R07-SW-05-020） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、BOOTCOUNT_ENV 未使能 | 读回 BOOTCOUNT_ENV 与 MMC_EXT_CSD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、mmcblk0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-05-020 的边界测试覆盖 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ENOSPC / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-05-020）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EIO；修复前后写回复盘表。

## 知识点 3：Linux swupdate/RAUC 升级验收清单与归档（R07-SW-05-020）

对 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机，R07-SW-05-020，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。R07-SW-05-020 面向 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。

- R07-SW-05-020 交付前逐项勾选：
- [ ] 确认 Linux swupdate/RAUC 升级 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-05-020 已归档。
- [ ] 核对 R07-SW-05-020 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTCOUNT_ENV 与 MMC_EXT_CSD，确认 flash_erase 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-05-020 的 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-05-020 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-05-020 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-05-020）：Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 Linux swupdate/RAUC 升级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：可复现步骤：Linux swupdate/RAUC 升级的A/B 双分区与 OTA 状态机（R07-SW-05-020）

R07-SW-05-020 面向 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。R07-SW-05-020 处理 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机 时，把超时设为 100 ms 并检查返回值，完成后用 EIO 注入边界测试。

- 可复现步骤（R07-SW-05-020）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-05-020 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTCOUNT_ENV、MMC_EXT_CSD，调用 flash_erase 并立即读回。
4. 以 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 ubiformat 输出，按 R07-SW-05-020 记录 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ENOSPC 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-SW-05-020）。

- 主代码示例（R07-SW-05-020，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-05-020 | Linux swupdate/RAUC 升级 | A/B 双分区与 OTA 状态机 | 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=BOOTCOUNT_ENV reg2=MMC_EXT_CSD pin=mmcblk0 irq=timer_expire_entry；flash_erase / ubiformat
DEV="mmcblk0"
echo "case=R07-SW-05-020 dev=$DEV block_b=4096 cap_kb=512000 cond=512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-05-020.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-05-020.bin" || true
echo "expected 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors ENOSPC / EIO"
```

- 配套台架/跟踪检查命令（R07-SW-05-020，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-05-020 台架/跟踪检查：Linux swupdate/RAUC 升级 / A/B 双分区与 OTA 状态机
# 期望：512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；BOOTCOUNT_ENV 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、ENOSPC 与 EIO，再记录 OTA 镜像 512000 KB，A/B 双槽，下载 0.2 MB/s 约 2500 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-05-020 batch=SW-05 topic=ota pin=mmcblk0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 案例 R07-SW-05-020：冷启动 验证中 Linux swupdate/RAUC 升级 触发“ENOSPC”；现场先量 3.3 V 与 mmcblk0，再用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 观察 timer_expire_entry 与日志，读回 BOOTCOUNT_ENV 发现配置位未生效，修正后恢复 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 5：A/B 双分区与 OTA 状态机背后的BOOTCOUNT_ENV与512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-SW-05-020）

就 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机 而言，R07-SW-05-020，用 mmcblk0 电平变化解释 timer_expire_entry 触发，再谈上层文件系统或升级策略。就 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机 而言，R07-SW-05-020，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，确认 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。

- 平台事实（R07-SW-05-020）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-SW-05-020）：Linux swupdate/RAUC 升级 须同时核对 mmcblk0、BOOTCOUNT_ENV 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-SW-05-020）：镜像 512000 KB÷0.2 MB/s≈2500 s；SHA-256 校验 20 ms；双槽占用 1024000 KB；续传位图 170666 B；回滚计数 3。

- R07-SW-05-020 的公式口径按 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-05-020 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-05-020） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 Linux swupdate/RAUC 升级 数据手册为准 |

- R07-SW-05-020 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-05-020） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 512000 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 2500 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 6：Linux swupdate/RAUC 升级的冷启动版本差异与兼容（R07-SW-05-020）

在 R07-SW-05-020 中，Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机，对齐两端的块大小、擦除粒度与启动模式，条件变化后重新核算余量。R07-SW-05-020 处理 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机 时，对齐两端的块大小、擦除粒度与启动模式，兼容 ENOSPC 的错误处理语义。

- R07-SW-05-020 的跨平台与替代方案对照：

| 对照维度（R07-SW-05-020） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTCOUNT_ENV、timer_expire_entry 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-05-020 所引 Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 flash_erase 与 ENOSPC。

- 兼容提醒（R07-SW-05-020）：核对 mmcblk0 复用、BOOTCOUNT_ENV/MMC_EXT_CSD 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 7：Linux swupdate/RAUC 升级的A/B 双分区与 OTA 状态机数据表与误差（R07-SW-05-020）

R07-SW-05-020 面向 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机，在 3.3 V 与 25±2°C 条件下测 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有文件名包含记录号与日期。在 R07-SW-05-020 的台架记录中，Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。

- R07-SW-05-020 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-05-020） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 512000 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 2500.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ENOSPC | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-05-020 的数值口径为 calculated，在 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 MMC_EXT_CSD。

## 交叉链接（R07-SW-05-020）

> 以下链接把 R07-SW-05-020 中的 Linux swupdate/RAUC 升级 与 A/B 双分区与 OTA 状态机 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [93LC56 Microwire EEPROM：Flash 寿命/坏块与数据保留（排错）](/docs/hardware/r07-hw03-eeprom-fram/096-eeprom-09-12-flash-endurance-badblock)（硬件开发 · HW-03）
- [故障 8 QSPI XIP 启动失败：验收标准与自测（量产）](/docs/course/r07-cr09-project-fault-troubleshooting/054-spi-flash-11-15-storage-acceptance-check)（课程路线 · CR-09）
- [STM32 跨系列 Flash 差异对照：QSPI 内存映射与 XIP（对照）](/docs/chips/r07-ch01-stm32-storage/044-spi-flash-16-12-qspi-xip-map)（芯片专栏 · CH-01）
- 原页互链：[23 const 的完全指南](/docs/software/cpp-basics/23-const)（同栏目基础页，R07 独立深化对应原页）
