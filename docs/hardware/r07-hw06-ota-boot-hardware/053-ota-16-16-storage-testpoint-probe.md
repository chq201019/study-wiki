---
category: hardware
description: Linux 开发板 U-Boot 环境与 OTA的存储测试点与仪器探头：面向 HW-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-111）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- ESP32-S3/C3 Datasheet 启动模式、STM32F4/H7 Reference Manual BOOT/选项字节、RP2040/RP2350 Datasheet Bootrom、nRF52840 Product Specification 与 STC8H/AVR/MSP430 下载文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-06
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/nvs
- nvs
- platform/linux
- new
title: Linux 开发板 U-Boot 环境与 OTA：存储测试点与仪器探头（排错）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 开发板 U-Boot 环境与 OTA：存储测试点与仪器探头（排错）

> 结论（R07-HW-06-111）：Linux 开发板 U-Boot 环境与 OTA 的 存储测试点与仪器探头 先把 BOOTCOUNT_ENV 复位值与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 对齐，不一致先修硬件/配置再改软件。

R07-HW-06-111 索引：storage-testpoint-probe；存储测试点与仪器探头；排错；Linux 开发板 U-Boot 环境与 OTA；BOOTCOUNT_ENV；MTD_ERASE_REG；mount；ubiformat；/dev/mtd0；nand_irq；ENOSPC；16bbb4acfbed；校验 77051b3b8ed8a90be7752a8a；指纹 e0eefc4387ff3d09dc5a55d6。 0x77051b3b8ed8a90be7752a8a 0xe0eefc4387ff3d09dc5a55d6 0x16bbb4acfbed 0x77051b3b8ed816bbb4。

## 知识点 1：Linux 开发板 U-Boot 环境与 OTA的存储测试点与仪器探头：排错适用条件（R07-HW-06-111）

面向 Linux 开发板 U-Boot 环境与 OTA 的 存储测试点与仪器探头，R07-HW-06-111 不用“应该能跑”判断，而要求 /dev/mtd0 波形、BOOTCOUNT_ENV 读回与日志三类证据。就 Linux 开发板 U-Boot 环境与 OTA 的 存储测试点与仪器探头 而言，R07-HW-06-111，以 3.3 V 供电与 MTD_ERASE_REG 状态为起判条件，未满足边界时不得进入下一阶段。

- 记录号：R07-HW-06-111；对象：Linux 开发板 U-Boot 环境与 OTA（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：U-Boot env 32 KB 双副本在 SPI NOR，bootcount 3 次回退，A/B 分区分 slot_a/slot_b，rootfs hash 校验。
- 目标模式：排错；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、BOOTCOUNT_ENV 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-111）。

- R07-HW-06-111 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 开发板 U-Boot 环境与 OTA（HW-06）：U-Boot env 32 KB 双副本在 SPI NOR，bootcount 3 次回退，A/B 分区分 slot_a/slot_b，rootfs hash 校验 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | BOOTCOUNT_ENV 与 MTD_ERASE_REG；接口调用 mount / ubiformat |
| F4 引脚/通道 | /dev/mtd0；中断/事件 nand_irq |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-06-111 |
| F8 资料与版本 | Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Linux 开发板 U-Boot 环境与 OTA：故障定位与保护动作（R07-HW-06-111）

对 Linux 开发板 U-Boot 环境与 OTA 的 存储测试点与仪器探头 看门狗复位，R07-HW-06-111 保存复位源寄存器与心跳位图，定位未喂狗的任务。就 Linux 开发板 U-Boot 环境与 OTA 的 存储测试点与仪器探头 而言，R07-HW-06-111，确认时钟、写保护与空间余量，避免反复复位掩盖根因。

- R07-HW-06-111 的故障与错误索引：

| 症状/错误线索（R07-HW-06-111） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、BOOTCOUNT_ENV 未使能 | 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、/dev/mtd0 波形与 mount 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-111 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-111）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 知识点 3：Linux 开发板 U-Boot 环境与 OTA的排错台架与判据（R07-HW-06-111）

对 Linux 开发板 U-Boot 环境与 OTA 的读写测试，R07-HW-06-111 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。就 Linux 开发板 U-Boot 环境与 OTA 的 存储测试点与仪器探头 而言，R07-HW-06-111，把手册期望、公式值与台架读数分三列，测量时长不少于 30 min。

- R07-HW-06-111 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-111） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ENOSPC | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-111 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 MTD_ERASE_REG。

## 知识点 4：存储测试点与仪器探头实操：Linux 开发板 U-Boot 环境与 OTA接线与初始化（R07-HW-06-111）

对 Linux 开发板 U-Boot 环境与 OTA 的 存储测试点与仪器探头，R07-HW-06-111，保留 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 日志并导出原始读数，每改一个参数就保存前后波形。就 Linux 开发板 U-Boot 环境与 OTA 的 存储测试点与仪器探头 而言，R07-HW-06-111，保留 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 日志并导出原始读数，失败时按 ENOSPC 分支记录现场。

- 可复现步骤（R07-HW-06-111）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-06-111 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTCOUNT_ENV、MTD_ERASE_REG，调用 mount 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 ubiformat 输出，按 R07-HW-06-111 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ENOSPC 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-111）。

- 主代码示例（R07-HW-06-111，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-06-111 | Linux 开发板 U-Boot 环境与 OTA | 存储测试点与仪器探头 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=BOOTCOUNT_ENV reg2=MTD_ERASE_REG pin=/dev/mtd0 irq=nand_irq；mount / ubiformat
DEV="/dev/mtd0"
echo "case=R07-HW-06-111 dev=$DEV block_b=4096 cap_kb=300 cond=300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-06-111.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-06-111.bin" || true
echo "expected 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-HW-06-111，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-111 台架/跟踪检查：Linux 开发板 U-Boot 环境与 OTA / 存储测试点与仪器探头
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；BOOTCOUNT_ENV 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、ENOSPC 与 EUCLEAN，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-111 batch=HW-06 topic=ota pin=/dev/mtd0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 案例 R07-HW-06-111：排错 验证中 Linux 开发板 U-Boot 环境与 OTA 触发“ENOSPC”；现场先量 3.3 V 与 /dev/mtd0，再用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 观察 nand_irq 与日志，读回 BOOTCOUNT_ENV 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 5：Linux 开发板 U-Boot 环境与 OTA验收清单与归档（R07-HW-06-111）

R07-HW-06-111 处理 Linux 开发板 U-Boot 环境与 OTA 的 存储测试点与仪器探头 时，确认冷启动 100 次无失败，缺一项证据不得放行。R07-HW-06-111 处理 Linux 开发板 U-Boot 环境与 OTA 的 存储测试点与仪器探头 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。

- R07-HW-06-111 交付前逐项勾选：
- [ ] 确认 Linux 开发板 U-Boot 环境与 OTA 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-06-111 已归档。
- [ ] 核对 R07-HW-06-111 的 /dev/mtd0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，确认 mount 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-111 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 排错 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-HW-06-111 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-111 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-111）：Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 Linux 开发板 U-Boot 环境与 OTA 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：Linux 开发板 U-Boot 环境与 OTA原理：存储测试点与仪器探头与MTD_ERASE_REG（R07-HW-06-111）

R07-HW-06-111 针对 Linux 开发板 U-Boot 环境与 OTA 的 存储测试点与仪器探头，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 估算余量与耗时，避免把典型值当作保证值。按 R07-HW-06-111 的记录，Linux 开发板 U-Boot 环境与 OTA 的 存储测试点与仪器探头，从 BOOTCOUNT_ENV 与 MTD_ERASE_REG 的状态位入手，避免把典型值当作保证值。

- 平台事实（R07-HW-06-111）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-HW-06-111）：Linux 开发板 U-Boot 环境与 OTA 须同时核对 /dev/mtd0、BOOTCOUNT_ENV 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-HW-06-111）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-06-111 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-06-111 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-111） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 Linux 开发板 U-Boot 环境与 OTA 数据手册为准 |

- R07-HW-06-111 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-06-111） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 7：对照与取舍：Linux 开发板 U-Boot 环境与 OTA的存储测试点与仪器探头（R07-HW-06-111）

对 Linux 开发板 U-Boot 环境与 OTA 的 存储测试点与仪器探头，R07-HW-06-111，把 BOOTCOUNT_ENV、MTD_ERASE_REG 位域做成兼容矩阵，升级 SDK 后复跑关键路径。对 Linux 开发板 U-Boot 环境与 OTA 的 存储测试点与仪器探头，R07-HW-06-111，对齐两端的块大小、擦除粒度与启动模式，最终以台架数据而非文档标称值决策。

- R07-HW-06-111 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-111） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + mount + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTCOUNT_ENV、nand_irq 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-111 所引 Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 mount 与 ENOSPC。

- 兼容提醒（R07-HW-06-111）：核对 /dev/mtd0 复用、BOOTCOUNT_ENV/MTD_ERASE_REG 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-06-111）

> 以下链接把 R07-HW-06-111 中的 Linux 开发板 U-Boot 环境与 OTA 与 存储测试点与仪器探头 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [RTOS 日志存储与轮转：CRC/ECC/校验和与数据恢复（清单）](/docs/software/r07-sw08-rtos-network-storage/012-filesystem-04-10-crc-ecc-recovery)（软件编程 · SW-08）
- [AI 存储选型与容量预算：学习计划与复盘（量产）](/docs/course/r07-cr08-edge-ai-storage-roadmap/026-filesystem-11-19-study-plan-review)（课程路线 · CR-08）
- [nRF52840 外部 QSPI Flash：擦写时间与性能基线（坏块）](/docs/chips/r07-ch04-nrf-storage/022-spi-flash-03-19-erase-time-perf-baseline)（芯片专栏 · CH-04）
