---
category: hardware
description: Linux 开发板 U-Boot 环境与 OTA的存储接口引脚与供电：面向 HW-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-100）。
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
title: Linux 开发板 U-Boot 环境与 OTA：存储接口引脚与供电（双分区）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# Linux 开发板 U-Boot 环境与 OTA：存储接口引脚与供电（双分区）

> 工程提醒：R07-HW-06-100 要求同时留存固件/SDK 版本、300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 设置与 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 的测量证据。

R07-HW-06-100 索引：storage-pin-power；存储接口引脚与供电；双分区；Linux 开发板 U-Boot 环境与 OTA；BOOTCOUNT_ENV；UBI_PEB_HDR；flash_erase；ubiformat；/dev/ubi0；timer_expire_entry；EIO；550de4daceab；校验 aeb09172d65c6c1706a3219f；指纹 5824f4e003279922b5eda95e。 0xaeb09172d65c6c1706a3219f 0x5824f4e003279922b5eda95e 0x550de4daceab 0xaeb09172d65c550de4。

## 知识点 1：Linux 开发板 U-Boot 环境与 OTA的存储接口引脚与供电：双分区适用条件（R07-HW-06-100）

在 R07-HW-06-100 中，Linux 开发板 U-Boot 环境与 OTA 的 存储接口引脚与供电 被量化为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，并按 datasheet 口径分开记录。在 R07-HW-06-100 中，Linux 开发板 U-Boot 环境与 OTA 的 存储接口引脚与供电，把 Linux 开发板 U-Boot 环境与 OTA 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 300 KB、0.200664 MB/s、校验 20 ms、回滚 3 次。

- 记录号：R07-HW-06-100；对象：Linux 开发板 U-Boot 环境与 OTA（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：U-Boot env 32 KB 双副本在 SPI NOR，bootcount 3 次回退，A/B 分区分 slot_a/slot_b，rootfs hash 校验。
- 目标模式：双分区；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：/dev/ubi0 波形、BOOTCOUNT_ENV 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-100）。

- R07-HW-06-100 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Linux 开发板 U-Boot 环境与 OTA（HW-06）：U-Boot env 32 KB 双副本在 SPI NOR，bootcount 3 次回退，A/B 分区分 slot_a/slot_b，rootfs hash 校验 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | BOOTCOUNT_ENV 与 UBI_PEB_HDR；接口调用 flash_erase / ubiformat |
| F4 引脚/通道 | /dev/ubi0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-HW-06-100 |
| F8 资料与版本 | Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：Linux 开发板 U-Boot 环境与 OTA常见失败模式与ENOSPC（R07-HW-06-100）

对 Linux 开发板 U-Boot 环境与 OTA 的 存储接口引脚与供电，R07-HW-06-100，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。R07-HW-06-100 面向 Linux 开发板 U-Boot 环境与 OTA 的 存储接口引脚与供电，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-HW-06-100 的故障与错误索引：

| 症状/错误线索（R07-HW-06-100） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | /dev/ubi0 复用、供电未起、BOOTCOUNT_ENV 未使能 | 读回 BOOTCOUNT_ENV 与 UBI_PEB_HDR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、/dev/ubi0 波形与 flash_erase 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-100 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-100）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 知识点 3：移植视角：存储接口引脚与供电的另一种实现（R07-HW-06-100）

Linux 开发板 U-Boot 环境与 OTA 的 存储接口引脚与供电 在 R07-HW-06-100 里，检查 flash_erase 与 ubiformat 的超时单位与返回码，避免只凭典型值做选型结论。就 Linux 开发板 U-Boot 环境与 OTA 的 存储接口引脚与供电 而言，R07-HW-06-100，比较不同介质在容量、寿命与成本上的取舍，兼容 EIO 的错误处理语义。

- R07-HW-06-100 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-100） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + flash_erase + /dev/ubi0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | BOOTCOUNT_ENV、timer_expire_entry 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-100 所引 Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 flash_erase 与 EIO。

- 兼容提醒（R07-HW-06-100）：核对 /dev/ubi0 复用、BOOTCOUNT_ENV/UBI_PEB_HDR 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 4：Linux 开发板 U-Boot 环境与 OTA的双分区台架与判据（R07-HW-06-100）

在 R07-HW-06-100 中，Linux 开发板 U-Boot 环境与 OTA 的 存储接口引脚与供电，同时记录 /dev/ubi0 波形与 BOOTCOUNT_ENV 读回，确保第二个人能按记录复现。测量 Linux 开发板 U-Boot 环境与 OTA 的 存储接口引脚与供电 前，R07-HW-06-100 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。

- R07-HW-06-100 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-100） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EIO | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-100 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 /dev/ubi0 与 UBI_PEB_HDR。

## 知识点 5：Linux 开发板 U-Boot 环境与 OTA验收清单与归档（R07-HW-06-100）

在 R07-HW-06-100 的最终归档中，Linux 开发板 U-Boot 环境与 OTA 的 存储接口引脚与供电 必须保留原始日志/CSV、波形截图、寄存器转储与测试脚本。Linux 开发板 U-Boot 环境与 OTA 的 存储接口引脚与供电 在 R07-HW-06-100 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。

- R07-HW-06-100 交付前逐项勾选：
- [ ] 确认 Linux 开发板 U-Boot 环境与 OTA 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-HW-06-100 已归档。
- [ ] 核对 R07-HW-06-100 的 /dev/ubi0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 BOOTCOUNT_ENV 与 UBI_PEB_HDR，确认 flash_erase 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-100 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-HW-06-100 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-100 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-100）：Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 Linux 开发板 U-Boot 环境与 OTA 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：存储接口引脚与供电实操：Linux 开发板 U-Boot 环境与 OTA接线与初始化（R07-HW-06-100）

R07-HW-06-100 面向 Linux 开发板 U-Boot 环境与 OTA 的 存储接口引脚与供电，按 双分区 模式组织配置与校验步骤，完成后用 ENOSPC 注入边界测试。就 Linux 开发板 U-Boot 环境与 OTA 的 存储接口引脚与供电 而言，R07-HW-06-100，把超时设为 100 ms 并检查返回值，将结果写入验收记录与归档。

- 可复现步骤（R07-HW-06-100）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-HW-06-100 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 /dev/ubi0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 BOOTCOUNT_ENV、UBI_PEB_HDR，调用 flash_erase 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 /dev/ubi0 波形或日志与 ubiformat 输出，按 R07-HW-06-100 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EIO 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-100）。

- 主代码示例（R07-HW-06-100，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-HW-06-100 | Linux 开发板 U-Boot 环境与 OTA | 存储接口引脚与供电 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=BOOTCOUNT_ENV reg2=UBI_PEB_HDR pin=/dev/ubi0 irq=timer_expire_entry；flash_erase / ubiformat
DEV="/dev/ubi0"
echo "case=R07-HW-06-100 dev=$DEV block_b=4096 cap_kb=300 cond=300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-HW-06-100.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-HW-06-100.bin" || true
echo "expected 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-HW-06-100，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-100 台架/跟踪检查：Linux 开发板 U-Boot 环境与 OTA / 存储接口引脚与供电
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；BOOTCOUNT_ENV 读回与写入一致，/dev/ubi0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、EIO 与 ENOSPC，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-100 batch=HW-06 topic=ota pin=/dev/ubi0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 排障 R07-HW-06-100：Linux 开发板 U-Boot 环境与 OTA 的 存储接口引脚与供电 出现 EIO，复现条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 UBI_PEB_HDR 状态与 /dev/ubi0 波形后排除外围，确认 flash_erase 返回值被忽略，补错误检查后通过。

## 知识点 7：公式与事实：Linux 开发板 U-Boot 环境与 OTA的存储接口引脚与供电（R07-HW-06-100）

R07-HW-06-100 针对 Linux 开发板 U-Boot 环境与 OTA 的 存储接口引脚与供电，依据 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 手册核对位域与复位值，必要时回退到最小读写验证。Linux 开发板 U-Boot 环境与 OTA 的 存储接口引脚与供电 在 R07-HW-06-100 里，从 BOOTCOUNT_ENV 与 UBI_PEB_HDR 的状态位入手，与下方平台参数速查表交叉核对。

- 平台事实（R07-HW-06-100）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-HW-06-100）：Linux 开发板 U-Boot 环境与 OTA 须同时核对 /dev/ubi0、BOOTCOUNT_ENV 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-HW-06-100）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-06-100 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-06-100 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-100） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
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

- R07-HW-06-100 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-HW-06-100） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±1% |

## 交叉链接（R07-HW-06-100）

> 以下链接把 R07-HW-06-100 中的 Linux 开发板 U-Boot 环境与 OTA 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：Cargo.toml 清单：并发异步与线程安全（清单）](/docs/software/sw-02-deepen/008-shenhua-obj06-asp13)（软件编程 · SW-02）
- [量产认证 3 固件版本管理：常见卡点与突破（量产）](/docs/course/r07-cr10-production-interview/018-ota-08-16-storage-stuck-points)（课程路线 · CR-10）
- [RP2350 A/B 安全启动与签名：MCUboot/Bootloader 与回滚（高速）](/docs/chips/r07-ch03-rp2040-rp2350-storage/012-ota-08-09-mcuboot-rollback-map)（芯片专栏 · CH-03）
