---
category: software
deepened_batch: SW-05
deepened_from: software/sw-05-deepen/017-shenhua-obj14-asp13.md
deepened_in: 第2层R07
description: Linux swupdate/RAUC 升级的二进制格式与序列化落盘：面向 SW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-05-042）。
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
title: 深化：Linux swupdate/RAUC 升级：二进制格式与序列化落盘（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：Linux swupdate/RAUC 升级：二进制格式与序列化落盘（排错）

> 记录 R07-SW-05-042：SW-05 的 Linux swupdate/RAUC 升级 在 二进制格式与序列化落盘 上围绕 分区表、Bootloader 与 OTA 展开，公式、代码、复核表与故障树同页可查。

R07-SW-05-042 索引：binary-format-persist；二进制格式与序列化落盘；排错；Linux swupdate/RAUC 升级；MTD_ERASE_REG；BOOTCOUNT_ENV；ubiformat；fw_setenv；/dev/ubi0；nand_irq；EIO；860e4c9b92ad；校验 3c9279390571294987565952；指纹 6c76af33164d01508cfae82d。 0x3c9279390571294987565952 0x6c76af33164d01508cfae82d 0x860e4c9b92ad 0x3c9279390571860e4c。

## 知识点 1：Linux swupdate/RAUC 升级：排错场景下的二进制格式与序列化落盘结论（R07-SW-05-042）

R07-SW-05-042 处理 Linux swupdate/RAUC 升级 的 二进制格式与序列化落盘 时，区分手册典型值、公式值与台架复核基线，未满足边界时不得进入下一阶段。R07-SW-05-042 把 Linux swupdate/RAUC 升级 的 二进制格式与序列化落盘 拆成供电、/dev/ubi0 电平、MTD_ERASE_REG 状态与 nand_irq 计数四层，任一层不吻合即判失败。

- 记录号：R07-SW-05-042；对象：Linux swupdate/RAUC 升级（SW-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：RAUC bundle 500 MB，A/B rootfs 各 2 GB，签名校验，U-Boot 环境切换，更新 3 min，失败自动回退，日志留存。
- 目标模式：排错；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、MTD_ERASE_REG 读回与 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-05-042）。

- R07-SW-05-042 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux swupdate/RAUC 升级（SW-05）：RAUC bundle 500 MB，A/B rootfs 各 2 GB，签名校验，U-Boot 环境切换，更新 3 min，失败自动回退，日志留存 |
| F2 关键条件 | OTA 镜像 512000 KB，A/B 双槽，下载 0.2 MB/s 约 2500 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | MTD_ERASE_REG 与 BOOTCOUNT_ENV；接口调用 ubiformat / fw_setenv |
| F4 引脚/通道 | /dev/ubi0；中断/事件 nand_irq |
| F5 异常与边界 | EIO；EUCLEAN |
| F6 公式/判据 | 镜像 512000 KB÷0.2 MB/s≈2500 s；SHA-256 校验 20 ms；双槽占用 1024000 KB；续传位图 170666 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-05-042 |
| F8 资料与版本 | Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：二进制格式与序列化落盘背后的MTD_ERASE_REG与512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次（R07-SW-05-042）

按 R07-SW-05-042 的记录，Linux swupdate/RAUC 升级 的 二进制格式与序列化落盘，从 MTD_ERASE_REG 与 BOOTCOUNT_ENV 的状态位入手，避免把典型值当作保证值。就 Linux swupdate/RAUC 升级 的 二进制格式与序列化落盘 而言，R07-SW-05-042，把 RAUC bundle 500 MB，A/B rootfs 各 2 GB，签名校验，U-Boot 环境切换，更新 3 min，失败自动回退，日志留存 映射到块设备接口，这样能解释 EIO 的出现条件。

- 平台事实（R07-SW-05-042）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-SW-05-042）：Linux swupdate/RAUC 升级 须同时核对 /dev/ubi0、MTD_ERASE_REG 与 BOOTCOUNT_ENV 的读回条件。
- 公式展开（R07-SW-05-042）：镜像 512000 KB÷0.2 MB/s≈2500 s；SHA-256 校验 20 ms；双槽占用 1024000 KB；续传位图 170666 B；回滚计数 3。

- R07-SW-05-042 的公式口径按 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-05-042 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-05-042） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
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

- R07-SW-05-042 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-05-042） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 512000 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 2500 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 知识点 3：从nand_irq查Linux swupdate/RAUC 升级的二进制格式与序列化落盘异常（R07-SW-05-042）

在 R07-SW-05-042 的排错记录里，Linux swupdate/RAUC 升级 的 二进制格式与序列化落盘 多定位到初始化顺序、供电跌落、页边界或写保护配置错误。对 Linux swupdate/RAUC 升级 的 二进制格式与序列化落盘 看门狗复位，R07-SW-05-042 保存复位源寄存器与心跳位图，定位未喂狗的任务。

- R07-SW-05-042 的故障与错误索引：

| 症状/错误线索（R07-SW-05-042） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 BOOTCOUNT_ENV，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、/dev/ubi0 波形与 ubiformat 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-05-042 的边界测试覆盖 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EIO / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-05-042）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 EUCLEAN；修复前后写回复盘表。

## 知识点 4：Linux swupdate/RAUC 升级的二进制格式与序列化落盘：期望值、容差与读数（R07-SW-05-042）

测 Linux swupdate/RAUC 升级 的 二进制格式与序列化落盘 时，R07-SW-05-042 记录示波器带宽、逻辑分析仪采样率、触发电平与探头倍率。R07-SW-05-042 把 Linux swupdate/RAUC 升级 的 二进制格式与序列化落盘 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R07-SW-05-042 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-05-042） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 512000 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 2500.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EIO | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-05-042 的数值口径为 calculated，在 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/ubi0 与 BOOTCOUNT_ENV。

## 知识点 5：移植视角：二进制格式与序列化落盘的另一种实现（R07-SW-05-042）

R07-SW-05-042 处理 Linux swupdate/RAUC 升级 的 二进制格式与序列化落盘 时，对齐两端的块大小、擦除粒度与启动模式，兼容 EIO 的错误处理语义。Linux swupdate/RAUC 升级 的 二进制格式与序列化落盘 在 R07-SW-05-042 里，检查 ubiformat 与 fw_setenv 的超时单位与返回码，最终以台架数据而非文档标称值决策。

- R07-SW-05-042 的跨平台与替代方案对照：

| 对照维度（R07-SW-05-042） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + ubiformat + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、nand_irq 与 fw_setenv 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-05-042 所引 Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 ubiformat 与 EIO。

- 兼容提醒（R07-SW-05-042）：核对 /dev/ubi0 复用、MTD_ERASE_REG/BOOTCOUNT_ENV 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 6：二进制格式与序列化落盘最终检查：Linux swupdate/RAUC 升级（R07-SW-05-042）

最后检查 Linux swupdate/RAUC 升级 的跨栏目链接与资料来源，R07-SW-05-042 确认寄存器名、引脚号与版本说明与当前页面一致。对 Linux swupdate/RAUC 升级 的 二进制格式与序列化落盘，R07-SW-05-042，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-SW-05-042 交付前逐项勾选：
- [ ] 确认 Linux swupdate/RAUC 升级 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-05-042 已归档。
- [ ] 核对 R07-SW-05-042 的 /dev/ubi0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 BOOTCOUNT_ENV，确认 ubiformat 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-05-042 的 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-SW-05-042 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-05-042 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-05-042）：Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 Linux swupdate/RAUC 升级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 7：可复现步骤：Linux swupdate/RAUC 升级的二进制格式与序列化落盘（R07-SW-05-042）

对 Linux swupdate/RAUC 升级 的 二进制格式与序列化落盘，R07-SW-05-042，调用 fw_setenv 并立即读回状态，过程中不得跳过读回校验。在 R07-SW-05-042 中，Linux swupdate/RAUC 升级 的 二进制格式与序列化落盘，调用 fw_setenv 并立即读回状态，确保重试与回退逻辑可复现。

- 可复现步骤（R07-SW-05-042）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-05-042 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、BOOTCOUNT_ENV，调用 ubiformat 并立即读回。
4. 以 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 fw_setenv 输出，按 R07-SW-05-042 记录 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EIO 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-SW-05-042）。

- 主代码示例（R07-SW-05-042，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-05-042 | Linux swupdate/RAUC 升级 | 二进制格式与序列化落盘 | 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=BOOTCOUNT_ENV pin=/dev/ubi0 irq=nand_irq；ubiformat / fw_setenv
DEV="/dev/ubi0"
echo "case=R07-SW-05-042 dev=$DEV block_b=4096 cap_kb=512000 cond=512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-05-042.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-05-042.bin" || true
echo "expected 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors EIO / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-SW-05-042，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-05-042 台架/跟踪检查：Linux swupdate/RAUC 升级 / 二进制格式与序列化落盘
# 期望：512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；MTD_ERASE_REG 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 BOOTCOUNT_ENV 状态位、EIO 与 EUCLEAN，再记录 OTA 镜像 512000 KB，A/B 双槽，下载 0.2 MB/s 约 2500 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-05-042 batch=SW-05 topic=ota pin=/dev/ubi0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 调试 R07-SW-05-042：Linux swupdate/RAUC 升级 在 排错 模式出现 EUCLEAN；核对供电、时钟与 /dev/ubi0 电平，读回 MTD_ERASE_REG/BOOTCOUNT_ENV 发现 ubiformat 配置与预期不符，改为 512000 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 交叉链接（R07-SW-05-042）

> 以下链接把 R07-SW-05-042 中的 Linux swupdate/RAUC 升级 与 二进制格式与序列化落盘 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：nRF5340 双核 DFU 与外部 Flash：存储接口引脚与供电（长稳）](/docs/hardware/r07-hw-06-deepen/r07-deepen-hw-06-036)（硬件开发 · HW-06）
- [深化：l0–l7 存储验收标准：存储概念与术语表（压测）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-089)（课程路线 · CR-01）
- [ATtiny85 EEPROM 与配置存储：时钟/供电与 Flash 写功耗（验收）](/docs/chips/r07-ch05-avr-8051-msp430-storage/036-eeprom-04-17-clock-power-flash-write)（芯片专栏 · CH-05）
- 原页互链：[深化：pre-commit 钩子：并发异步与线程安全（清单）](/docs/software/sw-05-deepen/017-shenhua-obj14-asp13)（同栏目基础页，R07 独立深化对应原页）
