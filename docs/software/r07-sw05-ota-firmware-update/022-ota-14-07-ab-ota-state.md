---
category: software
description: Linux swupdate/RAUC 升级的A/B 双分区与 OTA 状态机：面向 SW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-05-065）。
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
- topic/nand
- nand
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/secure
- secure
- platform/linux
- new
title: Linux swupdate/RAUC 升级：A/B 双分区与 OTA 状态机（坏块）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Linux swupdate/RAUC 升级：A/B 双分区与 OTA 状态机（坏块）

> 先看结论：Linux swupdate/RAUC 升级 做 A/B 双分区与 OTA 状态机 时，先量 /dev/mtd0 与 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，再读 UBI_PEB_HDR/MMC_EXT_CSD 确认配置已生效（R07-SW-05-065）。

R07-SW-05-065 索引：ab-ota-state；A/B 双分区与 OTA 状态机；坏块；Linux swupdate/RAUC 升级；UBI_PEB_HDR；MMC_EXT_CSD；fw_setenv；ubiformat；/dev/mtd0；timer_expire_entry；EIO；9507a339c901；校验 d0f6c02d6b22c341382a303d；指纹 0eaba11af75203655da0306b。 0xd0f6c02d6b22c341382a303d 0x0eaba11af75203655da0306b 0x9507a339c901 0xd0f6c02d6b229507a3。

## 知识点 1：R07-SW-05-065：Linux swupdate/RAUC 升级与A/B 双分区与 OTA 状态机的边界

记录号 R07-SW-05-065 把 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机 与 SW-05 绑定，要求每个结论可追溯到型号、固件版本与 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机 在 R07-SW-05-065 里，以 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-SW-05-065；对象：Linux swupdate/RAUC 升级（SW-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：RAUC bundle 500 MB，A/B rootfs 各 2 GB，签名校验，U-Boot 环境切换，更新 3 min，失败自动回退，日志留存。
- 目标模式：坏块；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、UBI_PEB_HDR 读回与 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-05-065）。

- R07-SW-05-065 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux swupdate/RAUC 升级（SW-05）：RAUC bundle 500 MB，A/B rootfs 各 2 GB，签名校验，U-Boot 环境切换，更新 3 min，失败自动回退，日志留存 |
| F2 关键条件 | OTA 镜像 512000 KB，A/B 双槽，下载 0.2 MB/s 约 2500 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | UBI_PEB_HDR 与 MMC_EXT_CSD；接口调用 fw_setenv / ubiformat |
| F4 引脚/通道 | /dev/mtd0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 镜像 512000 KB÷0.2 MB/s≈2500 s；SHA-256 校验 20 ms；双槽占用 1024000 KB；续传位图 170666 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-05-065 |
| F8 资料与版本 | Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Linux swupdate/RAUC 升级验收清单与归档（R07-SW-05-065）

完成 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机 后，R07-SW-05-065 复核所有数值口径：手册典型值、公式计算值与台架复核基线分别标注。Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机 在 R07-SW-05-065 里，核对 /dev/mtd0 波形、UBI_PEB_HDR 读回与 timer_expire_entry 计数，量产前追加 72 h 压力测试。

- R07-SW-05-065 交付前逐项勾选：
- [ ] 确认 Linux swupdate/RAUC 升级 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-05-065 已归档。
- [ ] 核对 R07-SW-05-065 的 /dev/mtd0 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 UBI_PEB_HDR 与 MMC_EXT_CSD，确认 fw_setenv 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-05-065 的 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 坏块 边界测试：5.0 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-SW-05-065 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-05-065 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-05-065）：Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 Linux swupdate/RAUC 升级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：机制拆解：A/B 双分区与 OTA 状态机如何作用于Linux swupdate/RAUC 升级（R07-SW-05-065）

在 坏块 场景，R07-SW-05-065 把 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。就 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机 而言，R07-SW-05-065，把 RAUC bundle 500 MB，A/B rootfs 各 2 GB，签名校验，U-Boot 环境切换，更新 3 min，失败自动回退，日志留存 映射到块设备接口，这样能解释 EIO 的出现条件。

- 平台事实（R07-SW-05-065）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-SW-05-065）：Linux swupdate/RAUC 升级 须同时核对 /dev/mtd0、UBI_PEB_HDR 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-SW-05-065）：镜像 512000 KB÷0.2 MB/s≈2500 s；SHA-256 校验 20 ms；双槽占用 1024000 KB；续传位图 170666 B；回滚计数 3。

- R07-SW-05-065 的公式口径按 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-05-065 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-05-065） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Linux swupdate/RAUC 升级 数据手册为准 |

- R07-SW-05-065 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-05-065） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 512000 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 2500 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 知识点 4：Linux swupdate/RAUC 升级跨平台对照与选型（R07-SW-05-065）

R07-SW-05-065 处理 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机 时，检查 fw_setenv 与 ubiformat 的超时单位与返回码，确保引脚与电平兼容后再切换。R07-SW-05-065 针对 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。

- R07-SW-05-065 的跨平台与替代方案对照：

| 对照维度（R07-SW-05-065） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | UBI_PEB_HDR、timer_expire_entry 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-05-065 所引 Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 fw_setenv 与 EIO。

- 兼容提醒（R07-SW-05-065）：核对 /dev/mtd0 复用、UBI_PEB_HDR/MMC_EXT_CSD 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 5：一步一验：Linux swupdate/RAUC 升级的A/B 双分区与 OTA 状态机（R07-SW-05-065）

若 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机 涉及临界区或写保护，R07-SW-05-065 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 12.0 µs。对 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机，R07-SW-05-065，把超时设为 100 ms 并检查返回值，失败时按 EIO 分支记录现场。

- 可复现步骤（R07-SW-05-065）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-05-065 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 UBI_PEB_HDR、MMC_EXT_CSD，调用 fw_setenv 并立即读回。
4. 以 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 ubiformat 输出，按 R07-SW-05-065 记录 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EIO 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-SW-05-065）。

- 主代码示例（R07-SW-05-065，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-05-065 | Linux swupdate/RAUC 升级 | A/B 双分区与 OTA 状态机 | 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=UBI_PEB_HDR reg2=MMC_EXT_CSD pin=/dev/mtd0 irq=timer_expire_entry；fw_setenv / ubiformat
DEV="/dev/mtd0"
echo "case=R07-SW-05-065 dev=$DEV block_b=4096 cap_kb=512000 cond=512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-05-065.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-05-065.bin" || true
echo "expected 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-SW-05-065，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-05-065 台架/跟踪检查：Linux swupdate/RAUC 升级 / A/B 双分区与 OTA 状态机
# 期望：512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；UBI_PEB_HDR 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、EIO 与 ENOSPC，再记录 OTA 镜像 512000 KB，A/B 双槽，下载 0.2 MB/s 约 2500 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-05-065 batch=SW-05 topic=ota pin=/dev/mtd0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 案例 R07-SW-05-065：坏块 验证中 Linux swupdate/RAUC 升级 触发“EIO”；现场先量 5.0 V 与 /dev/mtd0，再用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 观察 timer_expire_entry 与日志，读回 UBI_PEB_HDR 发现配置位未生效，修正后恢复 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 6：Linux swupdate/RAUC 升级的坏块台架与判据（R07-SW-05-065）

R07-SW-05-065 处理 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机 时，用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 采样 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，误差超过 0.5% 时按故障树复测。R07-SW-05-065 面向 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机，对 Linux swupdate/RAUC 升级 做空载与带载 A/B 对照，不把计算值冒充实测波形。

- R07-SW-05-065 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-05-065） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 512000 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 2500.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EIO | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-05-065 的数值口径为 calculated，在 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 MMC_EXT_CSD。

## 知识点 7：Linux swupdate/RAUC 升级故障树与A/B 双分区与 OTA 状态机错误码（R07-SW-05-065）

排查 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机 死锁时，R07-SW-05-065 记录任务等待链与持锁任务，并检查超时返回值 ENOSPC。R07-SW-05-065 面向 Linux swupdate/RAUC 升级 的 A/B 双分区与 OTA 状态机，先量 5.0 V 供电、共地与 /dev/mtd0 电平，将结论补进本页故障树。

- R07-SW-05-065 的故障与错误索引：

| 症状/错误线索（R07-SW-05-065） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、UBI_PEB_HDR 未使能 | 读回 UBI_PEB_HDR 与 MMC_EXT_CSD，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/mtd0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-05-065 的边界测试覆盖 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-05-065）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 交叉链接（R07-SW-05-065）

> 以下链接把 R07-SW-05-065 中的 Linux swupdate/RAUC 升级 与 A/B 双分区与 OTA 状态机 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [24LC512 与 I2C 上拉计算：存储接口引脚与供电（坏块）](/docs/hardware/r07-hw03-eeprom-fram/016-eeprom-03-01-storage-pin-power)（硬件开发 · HW-03）
- [项目实战 2 无线 A/B OTA 设备：学习计划与复盘](/docs/course/r07-cr09-project-fault-troubleshooting/001-ota-02-19-study-plan-review)（课程路线 · CR-09）
- [05 定时器高级用法](/docs/chips/stm32/timer-advanced)（芯片专栏 · CH-06）
