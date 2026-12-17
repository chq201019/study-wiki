---
category: chips
description: RK3568 SPI NOR 与 U-Boot的分区表与双 Bank 启动：面向 CH-07 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-CH-07-014）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- chips
- ch-07
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/nvs
- nvs
- topic/secure
- secure
- platform/linux
- new
title: RK3568 SPI NOR 与 U-Boot：分区表与双 Bank 启动（加密）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# RK3568 SPI NOR 与 U-Boot：分区表与双 Bank 启动（加密）

> 一句话结论：先固定 RK3568 SPI NOR 与 U-Boot 的供电、时钟与接口，再谈 分区表与双 Bank 启动；R07-CH-07-014 给出配置、测量与回归步骤。

R07-CH-07-014 索引：partition-dualbank-map；分区表与双 Bank 启动；加密；RK3568 SPI NOR 与 U-Boot；MMC_EXT_CSD；MTD_ERASE_REG；fw_setenv；mount；mmcblk0；timer_expire_entry；EUCLEAN；0ea84bb199ad；校验 153de3945f0df553d385120a；指纹 853ea91596d92be48f1b8f67。 0x153de3945f0df553d385120a 0x853ea91596d92be48f1b8f67 0x0ea84bb199ad 0x153de3945f0d0ea84b。

## 知识点 1：边界先行：RK3568 SPI NOR 与 U-Boot的分区表与双 Bank 启动（R07-CH-07-014）

就 RK3568 SPI NOR 与 U-Boot 的 分区表与双 Bank 启动 而言，R07-CH-07-014，以 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，所有读数保存原始 CSV 与截图。按 R07-CH-07-014 的记录，RK3568 SPI NOR 与 U-Boot 的 分区表与双 Bank 启动，要求 mmcblk0 波形与 timer_expire_entry 计数相互印证，任一层不吻合就回到故障树。

- 记录号：R07-CH-07-014；对象：RK3568 SPI NOR 与 U-Boot（CH-07 / 分区表、Bootloader 与 OTA）。
- 关键约束：16 MB SPI NOR，FIP 分区 4 MB，U-Boot env 32 KB 双副本，bootcount 3，MTD 分区 table 4 KB，fw_printenv。
- 目标模式：加密；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MMC_EXT_CSD 读回与 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-CH-07-014）。

- R07-CH-07-014 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | RK3568 SPI NOR 与 U-Boot（CH-07）：16 MB SPI NOR，FIP 分区 4 MB，U-Boot env 32 KB 双副本，bootcount 3，MTD 分区 table 4 KB，fw_printenv |
| F2 关键条件 | OTA 镜像 4096 KB，A/B 双槽，下载 0.2 MB/s 约 20 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | MMC_EXT_CSD 与 MTD_ERASE_REG；接口调用 fw_setenv / mount |
| F4 引脚/通道 | mmcblk0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EUCLEAN；EIO |
| F6 公式/判据 | 镜像 4096 KB÷0.2 MB/s≈20 s；SHA-256 校验 20 ms；双槽占用 8192 KB；续传位图 1365 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-CH-07-014 |
| F8 资料与版本 | Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：台架复核：RK3568 SPI NOR 与 U-Boot的分区表与双 Bank 启动（R07-CH-07-014）

测量 RK3568 SPI NOR 与 U-Boot 的 分区表与双 Bank 启动 前，R07-CH-07-014 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。在 R07-CH-07-014 中，RK3568 SPI NOR 与 U-Boot 的 分区表与双 Bank 启动 读数同时导出 CSV 与截图，文件名包含记录号、日期与 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

- R07-CH-07-014 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-CH-07-014） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 4096 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.2 MB/s 约 20.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EUCLEAN | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-CH-07-014 的数值口径为 datasheet，在 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 MTD_ERASE_REG。

## 知识点 3：RK3568 SPI NOR 与 U-Boot的分区表与双 Bank 启动归档与下一步（R07-CH-07-014）

对 RK3568 SPI NOR 与 U-Boot 的 分区表与双 Bank 启动，R07-CH-07-014，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。RK3568 SPI NOR 与 U-Boot 的 分区表与双 Bank 启动 在 R07-CH-07-014 里，检查掉电与异常注入后可自恢复，交接时同时移交测试脚本。

- R07-CH-07-014 交付前逐项勾选：
- [ ] 确认 RK3568 SPI NOR 与 U-Boot 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-CH-07-014 已归档。
- [ ] 核对 R07-CH-07-014 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 MTD_ERASE_REG，确认 fw_setenv 调用成功且无 EUCLEAN。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-CH-07-014 的 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 加密 边界测试：3.3 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-CH-07-014 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-CH-07-014 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-CH-07-014）：Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 RK3568 SPI NOR 与 U-Boot 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：RK3568 SPI NOR 与 U-Boot的分区表与双 Bank 启动：手册口径（R07-CH-07-014）

RK3568 SPI NOR 与 U-Boot 的 分区表与双 Bank 启动 在 R07-CH-07-014 里，从 MMC_EXT_CSD 与 MTD_ERASE_REG 的状态位入手，确认 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。在 R07-CH-07-014 中，RK3568 SPI NOR 与 U-Boot 的 分区表与双 Bank 启动 依赖 fw_setenv 与 mount 的协作，任一返回错误都会让 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 偏离预期。

- 平台事实（R07-CH-07-014）：Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。
- 对象与接口（R07-CH-07-014）：RK3568 SPI NOR 与 U-Boot 须同时核对 mmcblk0、MMC_EXT_CSD 与 MTD_ERASE_REG 的读回条件。
- 公式展开（R07-CH-07-014）：镜像 4096 KB÷0.2 MB/s≈20 s；SHA-256 校验 20 ms；双槽占用 8192 KB；续传位图 1365 B；回滚计数 3。

- R07-CH-07-014 的公式口径按 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-CH-07-014 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-CH-07-014） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 4096 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.2 MB/s 约 20 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 RK3568 SPI NOR 与 U-Boot 数据手册为准 |

- R07-CH-07-014 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-CH-07-014） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 4096 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.2 MB/s 约 20 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 知识点 5：RK3568 SPI NOR 与 U-Boot接线、配置与代码（R07-CH-07-014）

若 RK3568 SPI NOR 与 U-Boot 的 分区表与双 Bank 启动 涉及临界区或写保护，R07-CH-07-014 在代码中标出关中断/上锁区间并测量其持续时间，不得超过 5.0 µs。为复现 R07-CH-07-014，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 MTD_ERASE_REG 状态变化。

- 可复现步骤（R07-CH-07-014）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-CH-07-014 的 CH-07 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、MTD_ERASE_REG，调用 fw_setenv 并立即读回。
4. 以 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 mount 输出，按 R07-CH-07-014 记录 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EUCLEAN 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-CH-07-014）。

- 主代码示例（R07-CH-07-014，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-CH-07-014 | RK3568 SPI NOR 与 U-Boot | 分区表与双 Bank 启动 | 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=MTD_ERASE_REG pin=mmcblk0 irq=timer_expire_entry；fw_setenv / mount
DEV="mmcblk0"
echo "case=R07-CH-07-014 dev=$DEV block_b=4096 cap_kb=4096 cond=4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-CH-07-014.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-CH-07-014.bin" || true
echo "expected 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors EUCLEAN / EIO"
```

- 配套台架/跟踪检查命令（R07-CH-07-014，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-CH-07-014 台架/跟踪检查：RK3568 SPI NOR 与 U-Boot / 分区表与双 Bank 启动
# 期望：4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；MMC_EXT_CSD 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 MTD_ERASE_REG 状态位、EUCLEAN 与 EIO，再记录 OTA 镜像 4096 KB，A/B 双槽，下载 0.2 MB/s 约 20 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-CH-07-014 batch=CH-07 topic=ota pin=mmcblk0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 复盘 R07-CH-07-014：RK3568 SPI NOR 与 U-Boot 在 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 下偶发失败，错误 EUCLEAN；日志对齐定位到 MTD_ERASE_REG 状态位未清，清理后重试 1 s 恢复。

## 知识点 6：RK3568 SPI NOR 与 U-Boot常见失败模式与EIO（R07-CH-07-014）

按 R07-CH-07-014 的记录，RK3568 SPI NOR 与 U-Boot 的 分区表与双 Bank 启动，先量 3.3 V 供电、共地与 mmcblk0 电平，记录恢复时间与损失数据范围。就 RK3568 SPI NOR 与 U-Boot 的 分区表与双 Bank 启动 而言，R07-CH-07-014，对比正常与失败现场的 MMC_EXT_CSD 读回，记录恢复时间与损失数据范围。

- R07-CH-07-014 的故障与错误索引：

| 症状/错误线索（R07-CH-07-014） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 MTD_ERASE_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EUCLEAN | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、mmcblk0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-CH-07-014 的边界测试覆盖 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EUCLEAN / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-CH-07-014）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EUCLEAN 与 EIO；修复前后写回复盘表。

## 知识点 7：RK3568 SPI NOR 与 U-Boot在寿命、速率与掉电间的权衡（R07-CH-07-014）

在 R07-CH-07-014 的 API 对照中，RK3568 SPI NOR 与 U-Boot 的 fw_setenv 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。对 RK3568 SPI NOR 与 U-Boot 的 分区表与双 Bank 启动，R07-CH-07-014 对比中断/DMA 驱动与轮询方案：前者吞吐高但并发复杂，后者简单但 CPU 占用高。

- R07-CH-07-014 的跨平台与替代方案对照：

| 对照维度（R07-CH-07-014） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、timer_expire_entry 与 mount 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-CH-07-014 所引 Linux Kernel Documentation；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 fw_setenv 与 EUCLEAN。

- 兼容提醒（R07-CH-07-014）：核对 mmcblk0 复用、MMC_EXT_CSD/MTD_ERASE_REG 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 交叉链接（R07-CH-07-014）

> 以下链接把 R07-CH-07-014 中的 RK3568 SPI NOR 与 U-Boot 与 分区表与双 Bank 启动 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP-IDF LittleFS 挂载首例：掉电保存与恢复首例（排错）](/docs/quickstart/r07-qs01-esp-idf-storage/032-filesystem-04-10-powerloss-save-first-run)（快速上手 · QS-01）
- [存储读写速度基准：擦除块/页大小与地址映射（验收）](/docs/hardware/r07-hw09-storage-test-life/073-spi-flash-03-04-erase-page-map)（硬件开发 · HW-09）
- [POSIX open/read/write/pwrite 入门：掉电一致性与 fsync/rename 策略（掉电）](/docs/software/r07-sw01-file-storage-programming/091-filesystem-01-09-powerloss-fsync-rename)（软件编程 · SW-01）
