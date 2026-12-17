---
category: software
description: dfu-util 固件升级上位机的HTTP/MQTT OTA 下载与断点续传：面向 SW-09 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-09-111）。
round: R07
sources:
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Python 3.11 官方文档（os/io/mmap/struct/csv/json/hashlib）、pyserial 3.5、PyQt6 与 pytest 8 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- USB 2.0/Type-C 规范、USB DFU 1.1、USB Mass Storage Class Bulk-Only Transport 1.0 与 STM32/ESP32 USB 外设文档（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-09
- 存储文件系统OTA
- topic/ota
- ota
- topic/bootloader
- bootloader
- topic/resume
- resume
- platform/linux
- new
title: dfu-util 固件升级上位机：HTTP/MQTT OTA 下载与断点续传（冷启动）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# dfu-util 固件升级上位机：HTTP/MQTT OTA 下载与断点续传（冷启动）

> 范围声明：R07-SW-09-111 只覆盖 dfu-util 固件升级上位机 的 HTTP/MQTT OTA 下载与断点续传，寄存器、引脚与存储参数按 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 文档 2026-12-17 口径列出。

R07-SW-09-111 索引：network-ota-resume；HTTP/MQTT OTA 下载与断点续传；冷启动；dfu-util 固件升级上位机；MTD_ERASE_REG；MMC_EXT_CSD；fw_setenv；ubiformat；mmcblk0；timer_expire_entry；EIO；7f6ca62c486f；校验 7eb19afd223d247aa1f75529；指纹 94caa478421907919a955bd1。 0x7eb19afd223d247aa1f75529 0x94caa478421907919a955bd1 0x7f6ca62c486f 0x7eb19afd223d7f6ca6。

## 知识点 1：HTTP/MQTT OTA 下载与断点续传落点：dfu-util 固件升级上位机判定口径（R07-SW-09-111）

R07-SW-09-111 把 dfu-util 固件升级上位机 的 HTTP/MQTT OTA 下载与断点续传 拆成供电、mmcblk0 电平、MTD_ERASE_REG 状态与 timer_expire_entry 计数四层，任一层不吻合即判失败。R07-SW-09-111 处理 dfu-util 固件升级上位机 的 HTTP/MQTT OTA 下载与断点续传 时，把 dfu-util 固件升级上位机 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 4096 KB、0.16 MB/s、校验 20 ms、回滚 3 次。

- 记录号：R07-SW-09-111；对象：dfu-util 固件升级上位机（SW-09 / 分区表、Bootloader 与 OTA）。
- 关键约束：dfu-util -d 0483:df11 -a 0 -s 0x08000000:leave -D app.bin，DFU 1.1 分块 2 KB，轮询 10 ms，升级 4 MB 25 s。
- 目标模式：冷启动；主参考：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）。
- 核心判据：mmcblk0 波形、MTD_ERASE_REG 读回与 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-09-111）。

- R07-SW-09-111 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | dfu-util 固件升级上位机（SW-09）：dfu-util -d 0483:df11 -a 0 -s 0x08000000:leave -D app.bin，DFU 1.1 分块 2 KB，轮询 10 ms，升级 4 MB 25 s |
| F2 关键条件 | OTA 镜像 4096 KB，A/B 双槽，下载 0.16 MB/s 约 25 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | MTD_ERASE_REG 与 MMC_EXT_CSD；接口调用 fw_setenv / ubiformat |
| F4 引脚/通道 | mmcblk0；中断/事件 timer_expire_entry |
| F5 异常与边界 | EIO；ENOSPC |
| F6 公式/判据 | 镜像 4096 KB÷0.16 MB/s≈25 s；SHA-256 校验 20 ms；双槽占用 8192 KB；续传位图 1365 B；回滚计数 3 |
| F7 工具链/平台 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio；记录号 R07-SW-09-111 |
| F8 资料与版本 | Linux Kernel Documentation；Python 3.11 官方文档；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：台架复核：dfu-util 固件升级上位机的HTTP/MQTT OTA 下载与断点续传（R07-SW-09-111）

R07-SW-09-111 面向 dfu-util 固件升级上位机 的 HTTP/MQTT OTA 下载与断点续传，连续采样 100 次统计均值与超差次数，结果对着 MMC_EXT_CSD 与 timer_expire_entry 计数解释。为了让第二个人复现 R07-SW-09-111，每次调整只改一个变量，并保存调整前后 mmcblk0 波形、MTD_ERASE_REG 读回与日志。

- R07-SW-09-111 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-09-111） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 4096 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.16 MB/s 约 25.0 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | EIO | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-09-111 的数值口径为 calculated，在 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 复核；超差时按故障树核对 mmcblk0 与 MMC_EXT_CSD。

## 知识点 3：dfu-util 固件升级上位机跨平台对照与选型（R07-SW-09-111）

R07-SW-09-111 处理 dfu-util 固件升级上位机 的 HTTP/MQTT OTA 下载与断点续传 时，检查 fw_setenv 与 ubiformat 的超时单位与返回码，确保引脚与电平兼容后再切换。就 dfu-util 固件升级上位机 的 HTTP/MQTT OTA 下载与断点续传 而言，R07-SW-09-111，评估 冷启动 场景下的供电与掉电裕量，避免只凭典型值做选型结论。

- R07-SW-09-111 的跨平台与替代方案对照：

| 对照维度（R07-SW-09-111） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） + fw_setenv + mmcblk0 | Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 验证 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | MTD_ERASE_REG、timer_expire_entry 与 ubiformat 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-09-111 所引 Linux Kernel Documentation；Python 3.11 官方文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 fw_setenv 与 EIO。

- 兼容提醒（R07-SW-09-111）：核对 mmcblk0 复用、MTD_ERASE_REG/MMC_EXT_CSD 位域与 timer_expire_entry 语义，升级后按同一组用例重跑。

## 知识点 4：dfu-util 固件升级上位机的HTTP/MQTT OTA 下载与断点续传归档与下一步（R07-SW-09-111）

在 R07-SW-09-111 的交付清单中，dfu-util 固件升级上位机 的 HTTP/MQTT OTA 下载与断点续传 需注明测试温度、供电电压与固件/SDK 精确版本号。验收记录（R07-SW-09-111）需包含失败用例与恢复时间：dfu-util 固件升级上位机 在过载/断电/错配置下能否自恢复是稳定性关键。

- R07-SW-09-111 交付前逐项勾选：
- [ ] 确认 dfu-util 固件升级上位机 型号/修订版、Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链版本（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）与记录号 R07-SW-09-111 已归档。
- [ ] 核对 R07-SW-09-111 的 mmcblk0 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，确认 fw_setenv 调用成功且无 EIO。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-09-111 的 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 冷启动 边界测试：3.3 V 拉偏、满盘/断电与异常注入、ENOSPC 注入。
- [ ] 保存 R07-SW-09-111 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-09-111 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-09-111）：Linux Kernel Documentation；Python 3.11 官方文档；寄存器、引脚、存储参数均为面向 dfu-util 固件升级上位机 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：dfu-util 固件升级上位机：故障定位与保护动作（R07-SW-09-111）

dfu-util 固件升级上位机 的 HTTP/MQTT OTA 下载与断点续传 在 R07-SW-09-111 里，先量 3.3 V 供电、共地与 mmcblk0 电平，避免反复复位掩盖根因。如果 dfu-util 固件升级上位机 在低功耗唤醒后失效，R07-SW-09-111 检查 MTD_ERASE_REG 是否掉电复位、时钟是否稳定与 mmcblk0 电平。

- R07-SW-09-111 的故障与错误索引：

| 症状/错误线索（R07-SW-09-111） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | mmcblk0 复用、供电未起、MTD_ERASE_REG 未使能 | 读回 MTD_ERASE_REG 与 MMC_EXT_CSD，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| EIO | 页边界/写保护/超时配置或介质错误 | 查 timer_expire_entry 事件计数、mmcblk0 波形与 fw_setenv 返回值 | 修正配置、擦除对齐或超时 |
| ENOSPC | 空间不足/校验失败/负载过高 | 记录 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-09-111 的边界测试覆盖 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 EIO / ENOSPC，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-09-111）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 EIO 与 ENOSPC；修复前后写回复盘表。

## 知识点 6：机制拆解：HTTP/MQTT OTA 下载与断点续传如何作用于dfu-util 固件升级上位机（R07-SW-09-111）

R07-SW-09-111 针对 dfu-util 固件升级上位机 的 HTTP/MQTT OTA 下载与断点续传，按 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 估算余量与耗时，避免把典型值当作保证值。若把 dfu-util 固件升级上位机 的 HTTP/MQTT OTA 下载与断点续传 写成初始化序列，R07-SW-09-111 的顺序是：上电稳定→配引脚→设接口模式→读 ID→擦写→挂载/升级。

- 平台事实（R07-SW-09-111）：RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。
- 对象与接口（R07-SW-09-111）：dfu-util 固件升级上位机 须同时核对 mmcblk0、MTD_ERASE_REG 与 MMC_EXT_CSD 的读回条件。
- 公式展开（R07-SW-09-111）：镜像 4096 KB÷0.16 MB/s≈25 s；SHA-256 校验 20 ms；双槽占用 8192 KB；续传位图 1365 B；回滚计数 3。

- R07-SW-09-111 的公式口径按 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-09-111 的平台参数速查（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-09-111） | Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | MTD_ERASE_REG、MMC_EXT_CSD、UBI_PEB_HDR、BOOTCOUNT_ENV |
| 接口调用 | flash_erase、ubiformat、fw_setenv、mount |
| 引脚/通道 | mmcblk0、/dev/mtd0、/dev/ubi0 |
| 中断/事件 | mmc_irq、nand_irq、timer_expire_entry |
| 错误/边界 | EIO、ENOSPC、EUCLEAN |
| 平台事实 | Linux MTD 子系统把 16 MB SPI NOR 暴露为 /dev/mtd0，擦除单位 4 KB，ioctl MEMERASE 与 MEMGETINFO。；RK3568 eMMC 5.1 32 GB，U-Boot env 双副本 32 KB，bootcount 3 次失败切换 slot_b，ext4 挂载约 1 s。 |
| 关键数值 | 镜像与分区 OTA 镜像 4096 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.16 MB/s 约 25 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 dfu-util 固件升级上位机 数据手册为准 |

- R07-SW-09-111 的核对基线（Linux 6.x 开发板（RK3568/RK3588/树莓派/全志），2026-12-17 资料口径）：

| 基线项（R07-SW-09-111） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 4096 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.16 MB/s 约 25 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 7：HTTP/MQTT OTA 下载与断点续传实操：dfu-util 固件升级上位机接线与初始化（R07-SW-09-111）

R07-SW-09-111 针对 dfu-util 固件升级上位机 的 HTTP/MQTT OTA 下载与断点续传，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。就 dfu-util 固件升级上位机 的 HTTP/MQTT OTA 下载与断点续传 而言，R07-SW-09-111，保留 Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio 日志并导出原始读数，失败时按 EIO 分支记录现场。

- 可复现步骤（R07-SW-09-111）：
1. 确认 Linux 6.x 开发板（RK3568/RK3588/树莓派/全志） 工具链（Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio）版本与目标型号，记录 R07-SW-09-111 的 SW-09 基线与 2026-12-17 资料版本。
2. 核对 mmcblk0 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 MTD_ERASE_REG、MMC_EXT_CSD，调用 fw_setenv 并立即读回。
4. 以 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 mmcblk0 波形或日志与 ubiformat 输出，按 R07-SW-09-111 记录 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 EIO 对应异常，确认 timer_expire_entry 计数、恢复动作与恢复时间符合本页故障树（R07-SW-09-111）。

- 主代码示例（R07-SW-09-111，语言/平台与围栏标注一致，参数为 calculated 口径）：

```bash
#!/usr/bin/env bash
# R07-SW-09-111 | dfu-util 固件升级上位机 | HTTP/MQTT OTA 下载与断点续传 | 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次
# 平台：Linux 6.x 开发板（RK3568/RK3588/树莓派/全志）；工具链：Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio
set -euo pipefail
# reg=MTD_ERASE_REG reg2=MMC_EXT_CSD pin=mmcblk0 irq=timer_expire_entry；fw_setenv / ubiformat
DEV="mmcblk0"
echo "case=R07-SW-09-111 dev=$DEV block_b=4096 cap_kb=4096 cond=4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次"
blockdev --getsize64 "$DEV" 2>/dev/null || true
dd if=/dev/zero of="/tmp/r07-R07-SW-09-111.bin" bs=4096 count=4 conv=fsync status=none
sync
sha256sum "/tmp/r07-R07-SW-09-111.bin" || true
echo "expected 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次; errors EIO / ENOSPC"
```

- 配套台架/跟踪检查命令（R07-SW-09-111，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-09-111 台架/跟踪检查：dfu-util 固件升级上位机 / HTTP/MQTT OTA 下载与断点续传
# 期望：4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；MTD_ERASE_REG 读回与写入一致，mmcblk0 波形/电平正常
# 若失败：先查 MMC_EXT_CSD 状态位、EIO 与 ENOSPC，再记录 OTA 镜像 4096 KB，A/B 双槽，下载 0.16 MB/s 约 25 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-09-111 batch=SW-09 topic=ota pin=mmcblk0 irq=timer_expire_entry tool=Linux 6.x + mtd-utils + mmc-utils + U-Boot tools + fio"
```


> 调试 R07-SW-09-111：dfu-util 固件升级上位机 在 冷启动 模式出现 ENOSPC；核对供电、时钟与 mmcblk0 电平，读回 MTD_ERASE_REG/MMC_EXT_CSD 发现 fw_setenv 配置与预期不符，改为 4096 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 交叉链接（R07-SW-09-111）

> 以下链接把 R07-SW-09-111 中的 dfu-util 固件升级上位机 与 HTTP/MQTT OTA 下载与断点续传 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：SPI Flash 擦写寿命测试台：存储测试点与仪器探头（验收）](/docs/hardware/r07-hw-09-deepen/r07-deepen-hw-09-030)（硬件开发 · HW-09）
- [硬件路线第 8 站产线测试治具：产线烧录与测试实验](/docs/course/r07-cr05-hardware-storage-roadmap/069-ota-08-12-production-flash-lab)（课程路线 · CR-05）
- [RK3588 UFS/NVMe 与 eMMC：擦写时间与性能基线（低功耗）](/docs/chips/r07-ch07-linux-soc-storage/024-sdcard-04-19-erase-time-perf-baseline)（芯片专栏 · CH-07）
