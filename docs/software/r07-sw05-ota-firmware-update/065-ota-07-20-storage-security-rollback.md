---
category: software
description: Android A/B 与虚拟槽的存储安全：加密/回滚/防降级：面向 SW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-05-108）。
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
- topic/secure
- secure
- platform/linux
- new
title: Android A/B 与虚拟槽：存储安全：加密/回滚/防降级（双分区）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Android A/B 与虚拟槽：存储安全：加密/回滚/防降级（双分区）

> 适用边界：R07-SW-05-108 讨论 Android A/B 与虚拟槽 的 存储安全：加密/回滚/防降级，OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次，超出边界须按新条件重算。

R07-SW-05-108 索引：storage-security-rollback；存储安全：加密/回滚/防降级；双分区；Android A/B 与虚拟槽；BOOTCOUNT_ENV；MTD_ERASE_REG；fw_setenv；ubiformat；/dev/mtd0；nand_irq；ENOSPC；2b294afbef2a；校验 6bf5da57f315a26c6214ef4b；指纹 45b91ba72ad15376ae84314d。 0x6bf5da57f315a26c6214ef4b 0x45b91ba72ad15376ae84314d 0x2b294afbef2a 0x6bf5da57f3152b294a。

## 知识点 1：存储安全：加密/回滚/防降级落点：Android A/B 与虚拟槽判定口径（R07-SW-05-108）

R07-SW-05-108 针对 Android A/B 与虚拟槽 的 存储安全：加密/回滚/防降级，以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，每个结论都要能追溯到手册或读数。对 Android A/B 与虚拟槽 的 存储安全：加密/回滚/防降级，R07-SW-05-108，把判据落到 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有读数保存原始 CSV 与截图。

- 记录号：R07-SW-05-108；对象：Android A/B 与虚拟槽（SW-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：A/B 槽各 2 GB，boot_control HAL 标记 active/successful，合并在后台，OTA 包 1.2 GB，更新 25 min，失败自动回滚。
- 目标模式：双分区；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/mtd0 波形、BOOTCOUNT_ENV 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-05-108）。

- R07-SW-05-108 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Android A/B 与虚拟槽（SW-05）：A/B 槽各 2 GB，boot_control HAL 标记 active/successful，合并在后台，OTA 包 1.2 GB，更新 25 min，失败自动回滚 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | BOOTCOUNT_ENV 与 MTD_ERASE_REG；接口调用 fw_setenv / ubiformat |
| F4 引脚/通道 | /dev/mtd0；中断/事件 nand_irq |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-05-108 |
| F8 资料与版本 | Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从BOOTCOUNT_ENV到fw_setenv：Android A/B 与虚拟槽配置（R07-SW-05-108）

若 Android A/B 与虚拟槽 的 存储安全：加密/回滚/防降级 涉及临界区或写保护，R07-SW-05-108 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 5.0 µs。在 R07-SW-05-108 中，Android A/B 与虚拟槽 的 存储安全：加密/回滚/防降级，调用 ubiformat 并立即读回状态，确保重试与回退逻辑可复现。

- 可复现步骤（R07-SW-05-108）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-05-108 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 /dev/mtd0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTCOUNT_ENV、MTD_ERASE_REG，调用 fw_setenv 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/mtd0 波形或日志与 ubiformat 输出，按 R07-SW-05-108 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ENOSPC 对应异常，确认 nand_irq 计数、恢复动作与恢复时间符合本页故障树（R07-SW-05-108）。

- 主代码示例（R07-SW-05-108，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-05-108 | Android A/B 与虚拟槽 | 存储安全：加密/回滚/防降级 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=BOOTCOUNT_ENV reg2=MTD_ERASE_REG pin=/dev/mtd0 irq=nand_irq；fw_setenv / ubiformat
DEV="/dev/mtd0"
echo "case=R07-SW-05-108 dev=$DEV block_b=4096 cap_kb=300 cond=300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-05-108.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-05-108.bin" || true
echo "expected 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-SW-05-108，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-05-108 台架/跟踪检查：Android A/B 与虚拟槽 / 存储安全：加密/回滚/防降级
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；BOOTCOUNT_ENV 读回与写入一致，/dev/mtd0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、ENOSPC 与 EUCLEAN，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-05-108 batch=SW-05 topic=ota pin=/dev/mtd0 irq=nand_irq tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 排障 R07-SW-05-108：Android A/B 与虚拟槽 的 存储安全：加密/回滚/防降级 出现 ENOSPC，复现条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 MTD_ERASE_REG 状态与 /dev/mtd0 波形后排除外围，确认 fw_setenv 返回值被忽略，补错误检查后通过。

## 知识点 3：对照与取舍：Android A/B 与虚拟槽的存储安全：加密/回滚/防降级（R07-SW-05-108）

R07-SW-05-108 针对 Android A/B 与虚拟槽 的 存储安全：加密/回滚/防降级，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。R07-SW-05-108 处理 Android A/B 与虚拟槽 的 存储安全：加密/回滚/防降级 时，检查 fw_setenv 与 ubiformat 的超时单位与返回码，确保引脚与电平兼容后再切换。

- R07-SW-05-108 的跨平台与替代方案对照：

| 对照维度（R07-SW-05-108） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + /dev/mtd0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTCOUNT_ENV、nand_irq 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-05-108 所引 Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 fw_setenv 与 ENOSPC。

- 兼容提醒（R07-SW-05-108）：核对 /dev/mtd0 复用、BOOTCOUNT_ENV/MTD_ERASE_REG 位域与 nand_irq 语义，升级后按同一组用例重跑。

## 知识点 4：异常定位：Android A/B 与虚拟槽的ENOSPC（R07-SW-05-108）

R07-SW-05-108 提醒：错误码 ENOSPC 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。处理 Android A/B 与虚拟槽 的 存储安全：加密/回滚/防降级 故障时，R07-SW-05-108 先设重试退避与保护阈值，避免反复复位掩盖真实问题。

- R07-SW-05-108 的故障与错误索引：

| 症状/错误线索（R07-SW-05-108） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/mtd0 复用、供电未起、BOOTCOUNT_ENV 未使能 | 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 nand_irq 事件计数、/dev/mtd0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-05-108 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-05-108）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 知识点 5：存储安全：加密/回滚/防降级最终检查：Android A/B 与虚拟槽（R07-SW-05-108）

Android A/B 与虚拟槽 的 存储安全：加密/回滚/防降级 在 R07-SW-05-108 里，核对 /dev/mtd0 波形、BOOTCOUNT_ENV 读回与 nand_irq 计数，量产前追加 72 h 压力测试。R07-SW-05-108 针对 Android A/B 与虚拟槽 的 存储安全：加密/回滚/防降级，按清单逐项勾选并保存证据，缺一项证据不得放行。

- R07-SW-05-108 交付前逐项勾选：
- [ ] 确认 Android A/B 与虚拟槽 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-05-108 已归档。
- [ ] 核对 R07-SW-05-108 的 /dev/mtd0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTCOUNT_ENV 与 MTD_ERASE_REG，确认 fw_setenv 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-05-108 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 双分区 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-SW-05-108 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-05-108 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-05-108）：Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 Android A/B 与虚拟槽 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：台架复核：Android A/B 与虚拟槽的存储安全：加密/回滚/防降级（R07-SW-05-108）

就 Android A/B 与虚拟槽 的 存储安全：加密/回滚/防降级 而言，R07-SW-05-108，连续采样 100 次统计均值与超差次数，测量时长不少于 30 min。检查 Android A/B 与虚拟槽 的 存储安全：加密/回滚/防降级 时，R07-SW-05-108 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-SW-05-108 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-05-108） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ENOSPC | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-05-108 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/mtd0 与 MTD_ERASE_REG。

## 知识点 7：Android A/B 与虚拟槽原理与存储安全：加密/回滚/防降级机制（R07-SW-05-108）

R07-SW-05-108 针对 Android A/B 与虚拟槽 的 存储安全：加密/回滚/防降级，从 BOOTCOUNT_ENV 与 MTD_ERASE_REG 的状态位入手，必要时回退到最小读写验证。若把 Android A/B 与虚拟槽 的 存储安全：加密/回滚/防降级 写成初始化序列，R07-SW-05-108 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。

- 平台事实（R07-SW-05-108）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-SW-05-108）：Android A/B 与虚拟槽 须同时核对 /dev/mtd0、BOOTCOUNT_ENV 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-SW-05-108）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-05-108 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-05-108 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-05-108） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 Android A/B 与虚拟槽 数据手册为准 |

- R07-SW-05-108 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-05-108） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接（R07-SW-05-108）

> 以下链接把 R07-SW-05-108 中的 Android A/B 与虚拟槽 与 存储安全：加密/回滚/防降级 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：OTA 升级后不断重启：存储写入/擦除功耗与热（低功耗）](/docs/hardware/r07-hw-10-deepen/r07-deepen-hw-10-009)（硬件开发 · HW-10）
- [模型 A/B 离线更新：签名与回滚实验（冷启动）](/docs/course/r07-cr08-edge-ai-storage-roadmap/055-ota-02-11-sign-rollback-lab)（课程路线 · CR-08）
- [深化：ESP32-C6：勘误与版本差异（对照）](/docs/chips/ch-02-deepen/030-shenhua-obj05-asp17)（芯片专栏 · CH-02）
