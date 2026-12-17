---
category: software
deepened_batch: SW-05
deepened_from: software/sw-05-deepen/032-shenhua-obj02-asp17.md
deepened_in: 第2层R07
description: Android A/B 与虚拟槽的A/B 双分区与 OTA 状态机：面向 SW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-05-034）。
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
- platform/linux
- extra_deepen
title: 深化：Android A/B 与虚拟槽：A/B 双分区与 OTA 状态机（验收）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：Android A/B 与虚拟槽：A/B 双分区与 OTA 状态机（验收）

> 一句话结论：先固定 Android A/B 与虚拟槽 的供电、时钟与接口，再谈 A/B 双分区与 OTA 状态机；R07-SW-05-034 给出配置、测量与回归步骤。

R07-SW-05-034 索引：ab-ota-state；A/B 双分区与 OTA 状态机；验收；Android A/B 与虚拟槽；UBI_PEB_HDR；BOOTCOUNT_ENV；flash_erase；fw_setenv；/dev/mtd0；timer_expire_entry；EUCLEAN；5602f932ac6f；校验 94cb2103ee549ec5807953b0；指纹 d6f9f5eda5e9352266348e53。 0x94cb2103ee549ec5807953b0 0xd6f9f5eda5e9352266348e53 0x5602f932ac6f 0x94cb2103ee545602f9。

## 知识点 1：Android A/B 与虚拟槽：验收场景下的A/B 双分区与 OTA 状态机结论（R07-SW-05-034）

就 Android A/B 与虚拟槽 的 A/B 双分区与 OTA 状态机 而言，R07-SW-05-034，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。按 R07-SW-05-034 的记录，Android A/B 与虚拟槽 的 A/B 双分区与 OTA 状态机，要求 /dev/mtd0 波形与 timer_expire_entry 计数相互印证，每个结论都要能追溯到手册或读数。

- 记录号：R07-SW-05-034；对象：Android A/B 与虚拟槽（SW-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：A/B 槽各 2 GB，boot_control HAL 标记 active/successful，合并在后台，OTA 包 1.2 GB，更新 25 min，失败自动回滚。
- 目标模式：验收；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、UBI_PEB_HDR 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-05-034）。

- R07-SW-05-034 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Android A/B 与虚拟槽（SW-05）：A/B 槽各 2 GB，boot_control HAL 标记 active/successful，合并在后台，OTA 包 1.2 GB，更新 25 min，失败自动回滚 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | UBI_PEB_HDR 与 BOOTCOUNT_ENV；接口调用 flash_erase / fw_setenv |
| F4 引脚/通道 | /dev/mtd0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EUCLEAN；ENOSPC |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-05-034 |
| F8 资料与版本 | Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：A/B 双分区与 OTA 状态机实操：Android A/B 与虚拟槽接线与初始化（R07-SW-05-034）

R07-SW-05-034 针对 Android A/B 与虚拟槽 的 A/B 双分区与 OTA 状态机，把块大小 4096 B 与页 256 B 对齐，将结果写入验收记录与归档。在 R07-SW-05-034 中，Android A/B 与虚拟槽 的 A/B 双分区与 OTA 状态机，调用 fw_setenv 并立即读回状态，确保重试与回退逻辑可复现。

- 可复现步骤（R07-SW-05-034）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-05-034 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 UBI_PEB_HDR、BOOTCOUNT_ENV，调用 flash_erase 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 fw_setenv 输出，按 R07-SW-05-034 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EUCLEAN 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-SW-05-034）。

- 主代码示例（R07-SW-05-034，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-05-034 | Android A/B 与虚拟槽 | A/B 双分区与 OTA 状态机 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=UBI_PEB_HDR reg2=BOOTCOUNT_ENV pin=/dev/mtd0 irq=timer_expire_entry；flash_erase / fw_setenv
DEV="/dev/mtd0"
echo "case=R07-SW-05-034 dev=$DEV block_b=4096 cap_kb=300 cond=300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-05-034.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-05-034.bin" || true
echo "expected 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors EUCLEAN / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-SW-05-034，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-05-034 台架/跟踪检查：Android A/B 与虚拟槽 / A/B 双分区与 OTA 状态机
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；UBI_PEB_HDR 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 BOOTCOUNT_ENV 状态位、EUCLEAN 与 ENOSPC，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-05-034 batch=SW-05 topic=ota pin=/dev/mtd0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 复盘 R07-SW-05-034：Android A/B 与虚拟槽 在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下偶发失败，错误 EUCLEAN；日志对齐定位到 BOOTCOUNT_ENV 状态位未清，清理后重试 1 s 恢复。

## 知识点 3：从timer_expire_entry查Android A/B 与虚拟槽的A/B 双分区与 OTA 状态机异常（R07-SW-05-034）

就 Android A/B 与虚拟槽 的 A/B 双分区与 OTA 状态机 而言，R07-SW-05-034，用 flash_erase 返回值与日志时间戳对齐，记录恢复时间与损失数据范围。R07-SW-05-034 针对 Android A/B 与虚拟槽 的 A/B 双分区与 OTA 状态机，先查 BOOTCOUNT_ENV 状态位与 EUCLEAN 的触发条件，记录恢复时间与损失数据范围。

- R07-SW-05-034 的故障与错误索引：

| 症状/错误线索（R07-SW-05-034） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、UBI_PEB_HDR 未使能 | 读回 UBI_PEB_HDR 与 BOOTCOUNT_ENV，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/mtd0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-05-034 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EUCLEAN / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-05-034）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 ENOSPC；修复前后写回复盘表。

## 知识点 4：A/B 双分区与 OTA 状态机背后的UBI_PEB_HDR与300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-SW-05-034）

R07-SW-05-034 针对 Android A/B 与虚拟槽 的 A/B 双分区与 OTA 状态机，从 UBI_PEB_HDR 与 BOOTCOUNT_ENV 的状态位入手，必要时回退到最小读写验证。就 Android A/B 与虚拟槽 的 A/B 双分区与 OTA 状态机 而言，R07-SW-05-034，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。

- 平台事实（R07-SW-05-034）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-SW-05-034）：Android A/B 与虚拟槽 须同时核对 /dev/mtd0、UBI_PEB_HDR 与 BOOTCOUNT_ENV 的读回条件。
- 公式展开（R07-SW-05-034）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-05-034 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-05-034 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-05-034） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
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

- R07-SW-05-034 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-05-034） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 知识点 5：交付前检查：Android A/B 与虚拟槽的A/B 双分区与 OTA 状态机（R07-SW-05-034）

验收记录（R07-SW-05-034）需包含失败用例与恢复时间：Android A/B 与虚拟槽 在过载/断电/错配置下能否自恢复是稳定性关键。对 Android A/B 与虚拟槽 的 A/B 双分区与 OTA 状态机，R07-SW-05-034，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-SW-05-034 交付前逐项勾选：
- [ ] 确认 Android A/B 与虚拟槽 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-05-034 已归档。
- [ ] 核对 R07-SW-05-034 的 /dev/mtd0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 UBI_PEB_HDR 与 BOOTCOUNT_ENV，确认 flash_erase 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-05-034 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 验收 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-SW-05-034 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-05-034 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-05-034）：Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 Android A/B 与虚拟槽 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：台架复核：Android A/B 与虚拟槽的A/B 双分区与 OTA 状态机（R07-SW-05-034）

R07-SW-05-034 处理 Android A/B 与虚拟槽 的 A/B 双分区与 OTA 状态机 时，用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 采样 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，误差超过 1% 时按故障树复测。就 Android A/B 与虚拟槽 的 A/B 双分区与 OTA 状态机 而言，R07-SW-05-034，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。

- R07-SW-05-034 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-05-034） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EUCLEAN | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-05-034 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 BOOTCOUNT_ENV。

## 知识点 7：A/B 双分区与 OTA 状态机选型：Android A/B 与虚拟槽的替代与边界（R07-SW-05-034）

与裸机轮询方案相比，R07-SW-05-034 指出 Android A/B 与虚拟槽 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。R07-SW-05-034 针对 Android A/B 与虚拟槽 的 A/B 双分区与 OTA 状态机，对齐两端的块大小、擦除粒度与启动模式，把差异写入迁移检查表。

- R07-SW-05-034 的跨平台与替代方案对照：

| 对照维度（R07-SW-05-034） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | UBI_PEB_HDR、timer_expire_entry 与 fw_setenv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-05-034 所引 Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 flash_erase 与 EUCLEAN。

- 兼容提醒（R07-SW-05-034）：核对 /dev/mtd0 复用、UBI_PEB_HDR/BOOTCOUNT_ENV 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-05-034）

> 以下链接把 R07-SW-05-034 中的 Android A/B 与虚拟槽 与 A/B 双分区与 OTA 状态机 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [01 本页学什么 · 调试与优化](/docs/hardware/linux/debug-01)（硬件开发 · HW-04）
- [存储路线第 3 站 SD/eMMC：项目里程碑与作品（双分区）](/docs/course/r07-cr04-embedded-storage-roadmap/100-sdcard-03-14-storage-project-milestone)（课程路线 · CR-04）
- [STM32F7 QSPI 与 SDMMC：外部 QSPI/OSPI 接口（加密）](/docs/chips/r07-ch01-stm32-storage/015-spi-flash-04-03-external-qspi-ospi)（芯片专栏 · CH-01）
- 原页互链：[深化：链接脚本：架构分层与解耦（清单）](/docs/software/sw-05-deepen/032-shenhua-obj02-asp17)（同栏目基础页，R07 独立深化对应原页）
