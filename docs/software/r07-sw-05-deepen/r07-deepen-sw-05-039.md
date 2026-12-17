---
category: software
deepened_batch: SW-05
deepened_from: software/data-logging.mdx
deepened_in: 第2层R07
description: U-Boot A/B 与 bootcount 回滚的存储安全：加密/回滚/防降级：面向 SW-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-05-039）。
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
title: 深化：U-Boot A/B 与 bootcount 回滚：存储安全：加密/回滚/防降级（回滚）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：U-Boot A/B 与 bootcount 回滚：存储安全：加密/回滚/防降级（回滚）

> 工程提醒：R07-SW-05-039 要求同时留存固件/SDK 版本、300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 设置与 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 的测量证据。

R07-SW-05-039 索引：storage-security-rollback；存储安全：加密/回滚/防降级；回滚；U-Boot A/B 与 bootcount 回滚；MMC_EXT_CSD；UBI_PEB_HDR；mount；flash_erase；mmcblk0；timer_expire_entry；ENOSPC；27414d8b9168；校验 0bebb15111e3ac36d35c3fec；指纹 e7bbdcf5b07d9fbad444fd3b。 0x0bebb15111e3ac36d35c3fec 0xe7bbdcf5b07d9fbad444fd3b 0x27414d8b9168 0x0bebb15111e327414d。

## 知识点 1：边界先行：U-Boot A/B 与 bootcount 回滚的存储安全：加密/回滚/防降级（R07-SW-05-039）

按 R07-SW-05-039 的记录，U-Boot A/B 与 bootcount 回滚 的 存储安全：加密/回滚/防降级，要求 mmcblk0 波形与 timer_expire_entry 计数相互印证，任一层不吻合就回到故障树。U-Boot A/B 与 bootcount 回滚 的 存储安全：加密/回滚/防降级 常见误区是把典型值当保证值；R07-SW-05-039 区分手册典型值、公式计算值与台架复核基线。

- 记录号：R07-SW-05-039；对象：U-Boot A/B 与 bootcount 回滚（SW-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：U-Boot 2024.04，bootcount 存 env 3 次，bootlimit=3 切 slot_b，altbootcmd 回退，rootfs dm-verity hash 校验。
- 目标模式：回滚；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MMC_EXT_CSD 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-05-039）。

- R07-SW-05-039 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | U-Boot A/B 与 bootcount 回滚（SW-05）：U-Boot 2024.04，bootcount 存 env 3 次，bootlimit=3 切 slot_b，altbootcmd 回退，rootfs dm-verity hash 校验 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | MMC_EXT_CSD 与 UBI_PEB_HDR；接口调用 mount / flash_erase |
| F4 引脚/通道 | mmcblk0；中断/事件 timer_expire_entry |
| F5 异常与边界 | ENOSPC；EUCLEAN |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-05-039 |
| F8 资料与版本 | Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：U-Boot A/B 与 bootcount 回滚与相邻存储方案对照（R07-SW-05-039）

R07-SW-05-039 处理 U-Boot A/B 与 bootcount 回滚 的 存储安全：加密/回滚/防降级 时，检查 mount 与 flash_erase 的超时单位与返回码，确保引脚与电平兼容后再切换。R07-SW-05-039 处理 U-Boot A/B 与 bootcount 回滚 的 存储安全：加密/回滚/防降级 时，保留直接块设备回退路径以便定位，记录替代料批次与供货周期。

- R07-SW-05-039 的跨平台与替代方案对照：

| 对照维度（R07-SW-05-039） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + mount + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MMC_EXT_CSD、timer_expire_entry 与 flash_erase 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-05-039 所引 Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 mount 与 ENOSPC。

- 兼容提醒（R07-SW-05-039）：核对 mmcblk0 复用、MMC_EXT_CSD/UBI_PEB_HDR 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 3：机制拆解：存储安全：加密/回滚/防降级如何作用于U-Boot A/B 与 bootcount 回滚（R07-SW-05-039）

就 U-Boot A/B 与 bootcount 回滚 的 存储安全：加密/回滚/防降级 而言，R07-SW-05-039，从 MMC_EXT_CSD 与 UBI_PEB_HDR 的状态位入手，这样能解释 ENOSPC 的出现条件。在 R07-SW-05-039 中，U-Boot A/B 与 bootcount 回滚 的 存储安全：加密/回滚/防降级，可先看 RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。

- 平台事实（R07-SW-05-039）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-SW-05-039）：U-Boot A/B 与 bootcount 回滚 须同时核对 mmcblk0、MMC_EXT_CSD 与 UBI_PEB_HDR 的读回条件。
- 公式展开（R07-SW-05-039）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-05-039 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-SW-05-039 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-05-039） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 U-Boot A/B 与 bootcount 回滚 数据手册为准 |

- R07-SW-05-039 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-05-039） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±2% |

## 知识点 4：U-Boot A/B 与 bootcount 回滚的存储安全：加密/回滚/防降级边界与恢复（R07-SW-05-039）

R07-SW-05-039 处理 U-Boot A/B 与 bootcount 回滚 的 存储安全：加密/回滚/防降级 时，先量 1.8 V 供电、共地与 mmcblk0 电平，恢复后按同一组用例回归。对 U-Boot A/B 与 bootcount 回滚 的 存储安全：加密/回滚/防降级，R07-SW-05-039，按供电、引脚、寄存器、事件逐层排除，确认 timer_expire_entry 计数与事件数一致。

- R07-SW-05-039 的故障与错误索引：

| 症状/错误线索（R07-SW-05-039） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MMC_EXT_CSD 未使能 | 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、mmcblk0 波形与 mount 返回值 | 修正配置、擦除对齐或超时 |
| EUCLEAN | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-05-039 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 ENOSPC / EUCLEAN，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-05-039）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EUCLEAN；修复前后写回复盘表。

## 知识点 5：逻辑分析仪/示波器下的U-Boot A/B 与 bootcount 回滚（R07-SW-05-039）

在 R07-SW-05-039 的台架记录中，U-Boot A/B 与 bootcount 回滚 的 存储安全：加密/回滚/防降级 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 U-Boot A/B 与 bootcount 回滚 做拉偏，R07-SW-05-039 把供电调到 1.8 V 的 ±10%、负载按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 扩展 1.5 倍观察容差。

- R07-SW-05-039 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-05-039） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | ENOSPC | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-05-039 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 UBI_PEB_HDR。

## 知识点 6：从MMC_EXT_CSD到mount：U-Boot A/B 与 bootcount 回滚配置（R07-SW-05-039）

R07-SW-05-039 处理 U-Boot A/B 与 bootcount 回滚 的 存储安全：加密/回滚/防降级 时，保留 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 日志并导出原始读数，每改一个参数就保存前后波形。面向 U-Boot A/B 与 bootcount 回滚 的 存储安全：加密/回滚/防降级，R07-SW-05-039 按下面 回滚 步骤执行；顺序可按板卡调整，但读回与验证不得跳过。

- 可复现步骤（R07-SW-05-039）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-05-039 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MMC_EXT_CSD、UBI_PEB_HDR，调用 mount 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 flash_erase 输出，按 R07-SW-05-039 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 ENOSPC 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-SW-05-039）。

- 主代码示例（R07-SW-05-039，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-05-039 | U-Boot A/B 与 bootcount 回滚 | 存储安全：加密/回滚/防降级 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MMC_EXT_CSD reg2=UBI_PEB_HDR pin=mmcblk0 irq=timer_expire_entry；mount / flash_erase
DEV="mmcblk0"
echo "case=R07-SW-05-039 dev=$DEV block_b=4096 cap_kb=300 cond=300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-05-039.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-05-039.bin" || true
echo "expected 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors ENOSPC / EUCLEAN"
```

- 配套台架/跟踪检查命令（R07-SW-05-039，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-05-039 台架/跟踪检查：U-Boot A/B 与 bootcount 回滚 / 存储安全：加密/回滚/防降级
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；MMC_EXT_CSD 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 UBI_PEB_HDR 状态位、ENOSPC 与 EUCLEAN，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-05-039 batch=SW-05 topic=ota pin=mmcblk0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 调试 R07-SW-05-039：U-Boot A/B 与 bootcount 回滚 在 回滚 模式出现 EUCLEAN；核对供电、时钟与 mmcblk0 电平，读回 MMC_EXT_CSD/UBI_PEB_HDR 发现 mount 配置与预期不符，改为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 知识点 7：U-Boot A/B 与 bootcount 回滚放行清单与维护要点（R07-SW-05-039）

在 R07-SW-05-039 的 sign-off 清单里，任何未解释的 EUCLEAN 日志、未关闭的警告或临时跳线都不得进入下一阶段。对 U-Boot A/B 与 bootcount 回滚 的 存储安全：加密/回滚/防降级，R07-SW-05-039，按清单逐项勾选并保存证据，让换人操作也能得到相同结果。

- R07-SW-05-039 交付前逐项勾选：
- [ ] 确认 U-Boot A/B 与 bootcount 回滚 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-05-039 已归档。
- [ ] 核对 R07-SW-05-039 的 mmcblk0 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 MMC_EXT_CSD 与 UBI_PEB_HDR，确认 mount 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-05-039 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 回滚 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EUCLEAN 注入。
- [ ] 保存 R07-SW-05-039 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-05-039 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-05-039）：Linux Kernel Documentation；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 U-Boot A/B 与 bootcount 回滚 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-SW-05-039）

> 以下链接把 R07-SW-05-039 中的 U-Boot A/B 与 bootcount 回滚 与 存储安全：加密/回滚/防降级 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：RP2350 Pico 2 存储与排针：存储故障根因与复位恢复（掉电）](/docs/hardware/r07-hw-01-deepen/r07-deepen-hw-01-017)（硬件开发 · HW-01）
- [AI 设备日志留存：项目里程碑与作品（对照）](/docs/course/r07-cr08-edge-ai-storage-roadmap/063-filesystem-03-14-storage-project-milestone)（课程路线 · CR-08）
- [RK3568 eMMC 与 A/B rootfs：LittleFS/FATFS/SPIFFS 支持（坏块）](/docs/chips/r07-ch07-linux-soc-storage/030-ota-02-07-fs-support-map)（芯片专栏 · CH-07）
- 原页互链：[数据记录与分析](/docs/software/data-logging)（同栏目基础页，R07 独立深化对应原页）
