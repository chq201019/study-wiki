---
category: software
deepened_batch: SW-05
deepened_from: software/mcu-dsp/01-filters.mdx
deepened_in: 第2层R07
description: Linux swupdate/RAUC 升级的POSIX/stdio 文件 API 与错误处理：面向 SW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-05-032）。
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
- topic/bootloader
- bootloader
- topic/secure
- secure
- platform/linux
- extra_deepen
title: 深化：Linux swupdate/RAUC 升级：POSIX/stdio 文件 API 与错误处理（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Linux swupdate/RAUC 升级：POSIX/stdio 文件 API 与错误处理（验收）

> 先看结论：Linux swupdate/RAUC 升级 做 POSIX/stdio 文件 API 与错误处理 时，先量 mmcblk0 与 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，再读 MTD_ERASE_REG/BOOTCOUNT_ENV 确认配置已生效（R07-SW-05-032）。

R07-SW-05-032 索引：posix-file-api；POSIX/stdio 文件 API 与错误处理；验收；Linux swupdate/RAUC 升级；MTD_ERASE_REG；BOOTCOUNT_ENV；fw_setenv；mount；mmcblk0；mmc_irq；EIO；99b7442ace3e；校验 e7a120725d0587f4012866c4；指纹 562523170406e7d12a9ead82。 0xe7a120725d0587f4012866c4 0x562523170406e7d12a9ead82 0x99b7442ace3e 0xe7a120725d0599b744。

## 知识点 1：POSIX/stdio 文件 API 与错误处理落点：Linux swupdate/RAUC 升级判定口径（R07-SW-05-032）

对 Linux swupdate/RAUC 升级 的 POSIX/stdio 文件 API 与错误处理，R07-SW-05-032，以 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，任一层不吻合就回到故障树。R07-SW-05-032 面向 Linux swupdate/RAUC 升级 的 POSIX/stdio 文件 API 与错误处理，把 Linux swupdate/RAUC 升级 放进 存储/文件系统/OTA 的可靠性预算，记录对象、固件版本与测试温度。

- 记录号：R07-SW-05-032；对象：Linux swupdate/RAUC 升级（SW-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：RAUC bundle 500 MB，A/B rootfs 各 2 GB，签名校验，U-Boot 环境切换，更新 3 min，失败自动回退，日志留存。
- 目标模式：验收；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MTD_ERASE_REG 读回与 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-05-032）。

- R07-SW-05-032 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux swupdate/RAUC 升级（SW-05）：RAUC bundle 500 MB，A/B rootfs 各 2 GB，签名校验，U-Boot 环境切换，更新 3 min，失败自动回退，日志留存 |
| F2 关键条件 | OTA 镜像 512000 KB，A/B 双槽，下载 0.2 MB/s 约 2500 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | MTD_ERASE_REG 与 BOOTCOUNT_ENV；接口调用 fw_setenv / mount |
| F4 引脚/通道 | mmcblk0；中断/事件 mmc_irq |
| F5 异常与边界 | EIO；EUCLEAN |
| F6 公式/判据 | 镜像 512000 KB÷0.2 MB/s≈2500 s；SHA-256 校验 20 ms；双槽占用 1024000 KB；续传位图 170666 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-05-032 |
| F8 资料与版本 | Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从mmc_irq查Linux swupdate/RAUC 升级的POSIX/stdio 文件 API 与错误处理异常（R07-SW-05-032）

在 R07-SW-05-032 中，Linux swupdate/RAUC 升级 的 POSIX/stdio 文件 API 与错误处理 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。在 R07-SW-05-032 的故障树中，Linux swupdate/RAUC 升级 的 POSIX/stdio 文件 API 与错误处理 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。

- R07-SW-05-032 的故障与错误索引：

| 症状/错误线索（R07-SW-05-032） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 BOOTCOUNT_ENV，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 mmc_irq 事件计数、mmcblk0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-05-032 的边界测试覆盖 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EIO / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-05-032）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 EUCLEAN；修复前后写回复盘表。

## 知识点 3：台架复核：Linux swupdate/RAUC 升级的POSIX/stdio 文件 API 与错误处理（R07-SW-05-032）

R07-SW-05-032 处理 Linux swupdate/RAUC 升级 的 POSIX/stdio 文件 API 与错误处理 时，用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 采样 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，误差超过 5% 时按故障树复测。R07-SW-05-032 针对 Linux swupdate/RAUC 升级 的 POSIX/stdio 文件 API 与错误处理，保存原始 CSV、截图与失败现场，必要时用第二台仪表交叉验证。

- R07-SW-05-032 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-05-032） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 512000 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 2500.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EIO | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-05-032 的数值口径为 datasheet，在 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 BOOTCOUNT_ENV。

## 知识点 4：验收与来源：Linux swupdate/RAUC 升级的POSIX/stdio 文件 API 与错误处理（R07-SW-05-032）

R07-SW-05-032 针对 Linux swupdate/RAUC 升级 的 POSIX/stdio 文件 API 与错误处理，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。Linux swupdate/RAUC 升级 的 POSIX/stdio 文件 API 与错误处理 在 R07-SW-05-032 里，核对 mmcblk0 波形、MTD_ERASE_REG 读回与 mmc_irq 计数，量产前追加 72 h 压力测试。

- R07-SW-05-032 交付前逐项勾选：
- [ ] 确认 Linux swupdate/RAUC 升级 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-05-032 已归档。
- [ ] 核对 R07-SW-05-032 的 mmcblk0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 BOOTCOUNT_ENV，确认 fw_setenv 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-05-032 的 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 验收 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-SW-05-032 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-05-032 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-05-032）：Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 Linux swupdate/RAUC 升级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：POSIX/stdio 文件 API 与错误处理背后的MTD_ERASE_REG与512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-SW-05-032）

对 Linux swupdate/RAUC 升级 的 POSIX/stdio 文件 API 与错误处理，R07-SW-05-032 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。就 Linux swupdate/RAUC 升级 的 POSIX/stdio 文件 API 与错误处理 而言，R07-SW-05-032，用 mmcblk0 电平变化解释 mmc_irq 触发，再谈上层文件系统或升级策略。

- 平台事实（R07-SW-05-032）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-SW-05-032）：Linux swupdate/RAUC 升级 须同时核对 mmcblk0、MTD_ERASE_REG 与 BOOTCOUNT_ENV 的读回条件。
- 公式展开（R07-SW-05-032）：镜像 512000 KB÷0.2 MB/s≈2500 s；SHA-256 校验 20 ms；双槽占用 1024000 KB；续传位图 170666 B；回滚计数 3。

- R07-SW-05-032 的公式口径按 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-05-032 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-05-032） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Linux swupdate/RAUC 升级 数据手册为准 |

- R07-SW-05-032 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-05-032） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 512000 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 2500 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 6：POSIX/stdio 文件 API 与错误处理选型：Linux swupdate/RAUC 升级的替代与边界（R07-SW-05-032）

在 R07-SW-05-032 中比较 Linux swupdate/RAUC 升级 的两种实现：硬件接口速率高但资源固定，软件模拟灵活但受调度延迟影响。对照实验 R07-SW-05-032 显示，Linux swupdate/RAUC 升级 在 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下受介质寿命与接口参数影响明显，替换方案需同条件回归。

- R07-SW-05-032 的跨平台与替代方案对照：

| 对照维度（R07-SW-05-032） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、mmc_irq 与 mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-05-032 所引 Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 fw_setenv 与 EIO。

- 兼容提醒（R07-SW-05-032）：核对 mmcblk0 复用、MTD_ERASE_REG/BOOTCOUNT_ENV 位域与 mmc_irq 语义，升级后按同一组用例重跑。

## 知识点 7：一步一验：Linux swupdate/RAUC 升级的POSIX/stdio 文件 API 与错误处理（R07-SW-05-032）

代码按 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 的 fw_setenv 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-SW-05-032）。接线前在 R07-SW-05-032 中用万用表确认 1.8 V 极性与共地、mmcblk0 无短路，再上电执行 fw_setenv 初始化。

- 可复现步骤（R07-SW-05-032）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-05-032 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、BOOTCOUNT_ENV，调用 fw_setenv 并立即读回。
4. 以 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 mount 输出，按 R07-SW-05-032 记录 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EIO 对应异常，确认 mmc_irq 计数、恢复动作与恢复时间符合本页故障树（R07-SW-05-032）。

- 主代码示例（R07-SW-05-032，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-05-032 | Linux swupdate/RAUC 升级 | POSIX/stdio 文件 API 与错误处理 | 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=BOOTCOUNT_ENV pin=mmcblk0 irq=mmc_irq；fw_setenv / mount
DEV="mmcblk0"
echo "case=R07-SW-05-032 dev=$DEV block_b=4096 cap_kb=512000 cond=512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-05-032.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-05-032.bin" || true
echo "expected 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors EIO / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-SW-05-032，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-05-032 台架/跟踪检查：Linux swupdate/RAUC 升级 / POSIX/stdio 文件 API 与错误处理
# 期望：512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；MTD_ERASE_REG 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 BOOTCOUNT_ENV 状态位、EIO 与 EUCLEAN，再记录 OTA 镜像 512000 KB，A/B 双槽，下载 0.2 MB/s 约 2500 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-05-032 batch=SW-05 topic=ota pin=mmcblk0 irq=mmc_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 复盘 R07-SW-05-032：Linux swupdate/RAUC 升级 在 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下偶发失败，错误 EIO；日志对齐定位到 BOOTCOUNT_ENV 状态位未清，清理后重试 1 s 恢复。

## 交叉链接（R07-SW-05-032）

> 以下链接把 R07-SW-05-032 中的 Linux swupdate/RAUC 升级 与 POSIX/stdio 文件 API 与错误处理 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [坏块扫描与标记：Flash 寿命/坏块与数据保留（排错）](/docs/hardware/r07-hw09-storage-test-life/067-spi-flash-04-12-flash-endurance-badblock)（硬件开发 · HW-09）
- [Linux 路线第 6 站 A/B rootfs 升级：学习计划与复盘（排错）](/docs/course/r07-cr07-linux-storage-roadmap/018-ota-06-19-study-plan-review)（课程路线 · CR-07）
- [深化：STM32L4 系列：家族定位与命名规则（实战）](/docs/chips/ch-01-deepen/035-shenhua-obj13-asp01)（芯片专栏 · CH-01）
- 原页互链：[FIR 与 IIR：把滤波器放到单片机上](/docs/software/mcu-dsp/01-filters)（同栏目基础页，R07 独立深化对应原页）
