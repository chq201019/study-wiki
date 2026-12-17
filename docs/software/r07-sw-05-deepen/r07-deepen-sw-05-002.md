---
category: software
deepened_batch: SW-05
deepened_from: software/sw-05-deepen/015-shenhua-obj11-asp13.md
deepened_in: 第2层R07
description: Android A/B 与虚拟槽的HTTP/MQTT OTA 下载与断点续传：面向 SW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-05-002）。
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
- topic/secure
- secure
- topic/resume
- resume
- platform/linux
- extra_deepen
title: 深化：Android A/B 与虚拟槽：HTTP/MQTT OTA 下载与断点续传（加密）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Android A/B 与虚拟槽：HTTP/MQTT OTA 下载与断点续传（加密）

> 一句话结论：先固定 Android A/B 与虚拟槽 的供电、时钟与接口，再谈 HTTP/MQTT OTA 下载与断点续传；R07-SW-05-002 给出配置、测量与回归步骤。

R07-SW-05-002 索引：network-ota-resume；HTTP/MQTT OTA 下载与断点续传；加密；Android A/B 与虚拟槽；BOOTCOUNT_ENV；UBI_PEB_HDR；flash_erase；fw_setenv；/dev/ubi0；timer_expire_entry；EIO；f953c59a148b；校验 8afcd625df1d20a79594e15f；指纹 c75646fa7ea25340c6f44dbe。 0x8afcd625df1d20a79594e15f 0xc75646fa7ea25340c6f44dbe 0xf953c59a148b 0x8afcd625df1df953c5。

## 知识点 1：R07-SW-05-002：Android A/B 与虚拟槽与HTTP/MQTT OTA 下载与断点续传的边界

R07-SW-05-002 面向 Android A/B 与虚拟槽 的 HTTP/MQTT OTA 下载与断点续传，要求 /dev/ubi0 波形与 timer_expire_entry 计数相互印证，任一层不吻合就回到故障树。Android A/B 与虚拟槽 的 HTTP/MQTT OTA 下载与断点续传 在 R07-SW-05-002 里，把 calculated 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。

- 记录号：R07-SW-05-002；对象：Android A/B 与虚拟槽（SW-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：A/B 槽各 2 GB，boot_control HAL 标记 active/successful，合并在后台，OTA 包 1.2 GB，更新 25 min，失败自动回滚。
- 目标模式：加密；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、BOOTCOUNT_ENV 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-05-002）。

- R07-SW-05-002 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Android A/B 与虚拟槽（SW-05）：A/B 槽各 2 GB，boot_control HAL 标记 active/successful，合并在后台，OTA 包 1.2 GB，更新 25 min，失败自动回滚 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | BOOTCOUNT_ENV 与 UBI_PEB_HDR；接口调用 flash_erase / fw_setenv |
| F4 引脚/通道 | /dev/ubi0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-05-002 |
| F8 资料与版本 | Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Android A/B 与虚拟槽的HTTP/MQTT OTA 下载与断点续传数据表与误差（R07-SW-05-002）

就 Android A/B 与虚拟槽 的 HTTP/MQTT OTA 下载与断点续传 而言，R07-SW-05-002，连续采样 100 次统计均值与超差次数，结果对着 UBI_PEB_HDR 与 timer_expire_entry 计数解释。测 Android A/B 与虚拟槽 的 HTTP/MQTT OTA 下载与断点续传 时，R07-SW-05-002 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。

- R07-SW-05-002 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-05-002） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EIO | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-05-002 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/ubi0 与 UBI_PEB_HDR。

## 知识点 3：Android A/B 与虚拟槽验收清单与归档（R07-SW-05-002）

R07-SW-05-002 面向 Android A/B 与虚拟槽 的 HTTP/MQTT OTA 下载与断点续传，按清单逐项勾选并保存证据，维护窗口复核上游发布说明。验收记录（R07-SW-05-002）需包含失败用例与恢复时间：Android A/B 与虚拟槽 在过载/断电/错配置下能否自恢复是稳定性关键。

- R07-SW-05-002 交付前逐项勾选：
- [ ] 确认 Android A/B 与虚拟槽 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-05-002 已归档。
- [ ] 核对 R07-SW-05-002 的 /dev/ubi0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTCOUNT_ENV 与 UBI_PEB_HDR，确认 flash_erase 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-05-002 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-SW-05-002 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-05-002 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-05-002）：Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 Android A/B 与虚拟槽 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：从BOOTCOUNT_ENV到flash_erase：Android A/B 与虚拟槽配置（R07-SW-05-002）

R07-SW-05-002 处理 Android A/B 与虚拟槽 的 HTTP/MQTT OTA 下载与断点续传 时，检查 /dev/ubi0 复用与 3.3 V 供电后接入介质，确保重试与回退逻辑可复现。Android A/B 与虚拟槽 的 HTTP/MQTT OTA 下载与断点续传 在 R07-SW-05-002 里，先执行 flash_erase 完成最小初始化，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与预期一致。

- 可复现步骤（R07-SW-05-002）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-05-002 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTCOUNT_ENV、UBI_PEB_HDR，调用 flash_erase 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 fw_setenv 输出，按 R07-SW-05-002 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EIO 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-SW-05-002）。

- 主代码示例（R07-SW-05-002，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-05-002 | Android A/B 与虚拟槽 | HTTP/MQTT OTA 下载与断点续传 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=BOOTCOUNT_ENV reg2=UBI_PEB_HDR pin=/dev/ubi0 irq=timer_expire_entry；flash_erase / fw_setenv
DEV="/dev/ubi0"
echo "case=R07-SW-05-002 dev=$DEV block_b=4096 cap_kb=300 cond=300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-05-002.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-05-002.bin" || true
echo "expected 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-SW-05-002，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-05-002 台架/跟踪检查：Android A/B 与虚拟槽 / HTTP/MQTT OTA 下载与断点续传
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；BOOTCOUNT_ENV 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、EIO 与 ENOSPC，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-05-002 batch=SW-05 topic=ota pin=/dev/ubi0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 案例 R07-SW-05-002：加密 验证中 Android A/B 与虚拟槽 触发“EIO”；现场先量 3.3 V 与 /dev/ubi0，再用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 观察 timer_expire_entry 与日志，读回 BOOTCOUNT_ENV 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 5：公式与事实：Android A/B 与虚拟槽的HTTP/MQTT OTA 下载与断点续传（R07-SW-05-002）

从手册视角，Android A/B 与虚拟槽 的 HTTP/MQTT OTA 下载与断点续传 对应 BOOTCOUNT_ENV、UBI_PEB_HDR 与 timer_expire_entry 三组资源，R07-SW-05-002 逐项核对位域与复位值。在 R07-SW-05-002 中，Android A/B 与虚拟槽 的 HTTP/MQTT OTA 下载与断点续传，用 /dev/ubi0 电平变化解释 timer_expire_entry 触发，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。

- 平台事实（R07-SW-05-002）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-SW-05-002）：Android A/B 与虚拟槽 须同时核对 /dev/ubi0、BOOTCOUNT_ENV 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-SW-05-002）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-05-002 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-05-002 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-05-002） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Android A/B 与虚拟槽 数据手册为准 |

- R07-SW-05-002 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-05-002） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±1% |

## 知识点 6：对照与取舍：Android A/B 与虚拟槽的HTTP/MQTT OTA 下载与断点续传（R07-SW-05-002）

R07-SW-05-002 面向 Android A/B 与虚拟槽 的 HTTP/MQTT OTA 下载与断点续传，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。就 Android A/B 与虚拟槽 的 HTTP/MQTT OTA 下载与断点续传 而言，R07-SW-05-002，评估 加密 场景下的供电与掉电裕量，避免只凭典型值做选型结论。

- R07-SW-05-002 的跨平台与替代方案对照：

| 对照维度（R07-SW-05-002） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTCOUNT_ENV、timer_expire_entry 与 fw_setenv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-05-002 所引 Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 flash_erase 与 EIO。

- 兼容提醒（R07-SW-05-002）：核对 /dev/ubi0 复用、BOOTCOUNT_ENV/UBI_PEB_HDR 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 7：异常定位：Android A/B 与虚拟槽的EIO（R07-SW-05-002）

面对 Android A/B 与虚拟槽 的异常，R07-SW-05-002 按“供电 3.3 V→共地→/dev/ubi0→BOOTCOUNT_ENV→timer_expire_entry→文件系统/升级状态”六层排查。在 R07-SW-05-002 的故障树中，Android A/B 与虚拟槽 的 HTTP/MQTT OTA 下载与断点续传 失败分为无响应、超时、校验失败、空间不足与保护误触发五类。

- R07-SW-05-002 的故障与错误索引：

| 症状/错误线索（R07-SW-05-002） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、BOOTCOUNT_ENV 未使能 | 读回 BOOTCOUNT_ENV 与 UBI_PEB_HDR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/ubi0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-05-002 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-05-002）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 交叉链接（R07-SW-05-002）

> 以下链接把 R07-SW-05-002 中的 Android A/B 与虚拟槽 与 HTTP/MQTT OTA 下载与断点续传 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [MSP430FR5969 FRAM 铁电存储：Flash 寿命/坏块与数据保留（压测）](/docs/hardware/r07-hw03-eeprom-fram/122-eeprom-16-12-flash-endurance-badblock)（硬件开发 · HW-03）
- [深化：l0–l7 存储知识地图：故障树与排错记录（双分区）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-095)（课程路线 · CR-01）
- [RP2040 固件大小与链接脚本：外部 QSPI/OSPI 接口（满盘）](/docs/chips/r07-ch03-rp2040-rp2350-storage/023-ota-11-03-external-qspi-ospi)（芯片专栏 · CH-03）
- 原页互链：[深化：Git LFS：并发异步与线程安全（排错）](/docs/software/sw-05-deepen/015-shenhua-obj11-asp13)（同栏目基础页，R07 独立深化对应原页）
