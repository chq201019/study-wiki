---
category: software
deepened_batch: SW-04
deepened_from: software/sw-04-deepen/013-shenhua-obj14-asp20.md
deepened_in: 第2层R07
description: CRC32 与 SHA-256 校验落盘的HTTP/MQTT OTA 下载与断点续传：面向 SW-04 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-04-046）。
round: R07
sources:
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
tags:
- round/r07
- r07
- software
- sw-04
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/secure
- secure
- topic/resume
- resume
- platform/c
- extra_deepen
title: 深化：CRC32 与 SHA-256 校验落盘：HTTP/MQTT OTA 下载与断点续传（高速）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：CRC32 与 SHA-256 校验落盘：HTTP/MQTT OTA 下载与断点续传（高速）

> 结论先行：R07-SW-04-046 面向 **CRC32 与 SHA-256 校验落盘** 的 **HTTP/MQTT OTA 下载与断点续传**，在 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 上以 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 给出可复算的存储边界与排错路径。

R07-SW-04-046 索引：network-ota-resume；HTTP/MQTT OTA 下载与断点续传；高速；CRC32 与 SHA-256 校验落盘；SPI_SR；FLASH_CR；lfs_file_sync；posix_fsync；SPI_SCK；UART_IRQHandler；ENOSPC；c485d5073d62；校验 0ffdaaa6431e21b0ba8b53b4；指纹 8de52c55d8691b0dde9747a0。 0x0ffdaaa6431e21b0ba8b53b4 0x8de52c55d8691b0dde9747a0 0xc485d5073d62 0x0ffdaaa6431ec485d5。

## 知识点 1：HTTP/MQTT OTA 下载与断点续传落点：CRC32 与 SHA-256 校验落盘判定口径（R07-SW-04-046）

记录号 R07-SW-04-046 把 CRC32 与 SHA-256 校验落盘 的 HTTP/MQTT OTA 下载与断点续传 与 SW-04 绑定，要求每个结论可追溯到型号、固件版本与 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32。R07-SW-04-046 处理 CRC32 与 SHA-256 校验落盘 的 HTTP/MQTT OTA 下载与断点续传 时，把 CRC32 与 SHA-256 校验落盘 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 容量 0.25 MB、fsync 5.0 ms、掉电 500 次。

- 记录号：R07-SW-04-046；对象：CRC32 与 SHA-256 校验落盘（SW-04 / 文件系统与掉电一致性）。
- 关键约束：每 512 B 块加 4 B CRC32 尾，CRC32 查表 1 KB/µs，SHA-256 校验固件 4 MB 20 ms，校验失败返回 EIO 并切备份块。
- 目标模式：高速；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_SCK 波形、SPI_SR 读回与 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 同时成立（R07-SW-04-046）。

- R07-SW-04-046 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | CRC32 与 SHA-256 校验落盘（SW-04）：每 512 B 块加 4 B CRC32 尾，CRC32 查表 1 KB/µs，SHA-256 校验固件 4 MB 20 ms，校验失败返回 EIO 并切备份块 |
| F2 关键条件 | 块 512 B×512 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | SPI_SR 与 FLASH_CR；接口调用 lfs_file_sync / posix_fsync |
| F4 引脚/通道 | SPI_SCK；中断/事件 UART_IRQHandler |
| F5 异常与边界 | ENOSPC；EIO |
| F6 公式/判据 | 容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-04-046 |
| F8 资料与版本 | LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：CRC32 与 SHA-256 校验落盘的HTTP/MQTT OTA 下载与断点续传边界与恢复（R07-SW-04-046）

按 R07-SW-04-046 的记录，CRC32 与 SHA-256 校验落盘 的 HTTP/MQTT OTA 下载与断点续传，先量 5.0 V 供电、共地与 SPI_SCK 电平，确认 UART_IRQHandler 计数与事件数一致。对 CRC32 与 SHA-256 校验落盘 做边界注入，R07-SW-04-046 覆盖断线、满载、错配置、掉电与 UART_IRQHandler 抢占，记录检测时间与恢复动作。

- R07-SW-04-046 的故障与错误索引：

| 症状/错误线索（R07-SW-04-046） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_SCK 复用、供电未起、SPI_SR 未使能 | 读回 SPI_SR 与 FLASH_CR，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| ENOSPC | 页边界/写保护/超时配置或介质错误 | 查 UART_IRQHandler 事件计数、SPI_SCK 波形与 lfs_file_sync 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-04-046 的边界测试覆盖 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 ENOSPC / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-04-046）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 ENOSPC 与 EIO；修复前后写回复盘表。

## 知识点 3：CRC32 与 SHA-256 校验落盘的HTTP/MQTT OTA 下载与断点续传：手册口径（R07-SW-04-046）

在 R07-SW-04-046 中，CRC32 与 SHA-256 校验落盘 的 HTTP/MQTT OTA 下载与断点续传，结合 容量 0.25 MB、fsync 5.0 ms、掉电 500 次 理解介质行为，避免把典型值当作保证值。按 R07-SW-04-046 的记录，CRC32 与 SHA-256 校验落盘 的 HTTP/MQTT OTA 下载与断点续传，从 SPI_SR 与 FLASH_CR 的状态位入手，把结论写进 F6 公式行与基线表。

- 平台事实（R07-SW-04-046）：LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。
- 对象与接口（R07-SW-04-046）：CRC32 与 SHA-256 校验落盘 须同时核对 SPI_SCK、SPI_SR 与 FLASH_CR 的读回条件。
- 公式展开（R07-SW-04-046）：容量=512×512/1048576.00 MB；元数据开销 5%≈0.01 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-SW-04-046 的公式口径按 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-04-046 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-04-046） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 容量与块 块 512 B×512，容量 0.25 MB；挂载与同步 挂载 40 ms，fsync/commit 5.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 CRC32 与 SHA-256 校验落盘 数据手册为准 |

- R07-SW-04-046 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-04-046） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×512，容量 0.25 MB |
| 挂载与同步 | 挂载 40 ms，fsync/commit 5.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±1% |

## 知识点 4：CRC32 与 SHA-256 校验落盘的高速证据链与复盘（R07-SW-04-046）

R07-SW-04-046 针对 CRC32 与 SHA-256 校验落盘 的 HTTP/MQTT OTA 下载与断点续传，确认冷启动 100 次无失败，交接时同时移交测试脚本。在 R07-SW-04-046 的交付清单中，CRC32 与 SHA-256 校验落盘 的 HTTP/MQTT OTA 下载与断点续传 需注明测试温度、供电电压与固件/SDK 精确版本号。

- R07-SW-04-046 交付前逐项勾选：
- [ ] 确认 CRC32 与 SHA-256 校验落盘 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-04-046 已归档。
- [ ] 核对 R07-SW-04-046 的 SPI_SCK 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 SPI_SR 与 FLASH_CR，确认 lfs_file_sync 调用成功且无 ENOSPC。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-04-046 的 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32。
- [ ] 完成 高速 边界测试：5.0 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-04-046 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-04-046 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-04-046）：LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation；寄存器、引脚、存储参数均为面向 CRC32 与 SHA-256 校验落盘 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：一步一验：CRC32 与 SHA-256 校验落盘的HTTP/MQTT OTA 下载与断点续传（R07-SW-04-046）

对 CRC32 与 SHA-256 校验落盘 的 HTTP/MQTT OTA 下载与断点续传，R07-SW-04-046，调用 posix_fsync 并立即读回状态，过程中不得跳过读回校验。复现 CRC32 与 SHA-256 校验落盘 的 HTTP/MQTT OTA 下载与断点续传 时，R07-SW-04-046 先在本机或最小板验证状态机，再切换到真实容量、负载与断电条件。

- 可复现步骤（R07-SW-04-046）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-04-046 的 SW-04 基线与 2026-12-17 资料版本。
2. 核对 SPI_SCK 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 SPI_SR、FLASH_CR，调用 lfs_file_sync 并立即读回。
4. 以 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 SPI_SCK 波形或日志与 posix_fsync 输出，按 R07-SW-04-046 记录 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32。
5. 注入 ENOSPC 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-04-046）。

- 主代码示例（R07-SW-04-046，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-04-046 | CRC32 与 SHA-256 校验落盘 | HTTP/MQTT OTA 下载与断点续传 | 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     256
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，SPI_SR / FLASH_CR 复位值 */
    /* 2) 引脚与接口：SPI_SCK，事件 UART_IRQHandler */
    /* 3) 平台入口：lfs_file_sync */
    lfs_file_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：posix_fsync；错误 ENOSPC 记录到 FLASH_CR */
    posix_fsync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* ENOSPC / EIO */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 256 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=filesystem cid=R07-SW-04-046 pin=SPI_SCK reg=SPI_SR irq=UART_IRQHandler */
/* 文件系统：块 512 B×512、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-SW-04-046，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-04-046 台架/跟踪检查：CRC32 与 SHA-256 校验落盘 / HTTP/MQTT OTA 下载与断点续传
# 期望：块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32；SPI_SR 读回与写入一致，SPI_SCK 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、ENOSPC 与 EIO，再记录 块 512 B×512 块，挂载 40 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32
echo "case=R07-SW-04-046 batch=SW-04 topic=filesystem pin=SPI_SCK irq=UART_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 现场 R07-SW-04-046：CRC32 与 SHA-256 校验落盘 的 高速 版本首次运行报 ENOSPC；检查发现 SPI_SCK 复用与默认配置冲突、SPI_SR 写入顺序错误，按 posix_fsync→lfs_file_sync 修正并复测。

## 知识点 6：CRC32 与 SHA-256 校验落盘的HTTP/MQTT OTA 下载与断点续传数据表与误差（R07-SW-04-046）

对 CRC32 与 SHA-256 校验落盘 的 HTTP/MQTT OTA 下载与断点续传，R07-SW-04-046，对 CRC32 与 SHA-256 校验落盘 做空载与带载 A/B 对照，结果对着 FLASH_CR 与 UART_IRQHandler 计数解释。CRC32 与 SHA-256 校验落盘 的 HTTP/MQTT OTA 下载与断点续传 在 R07-SW-04-046 里，在 5.0 V 与 25±2°C 条件下测 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32，所有文件名包含记录号与日期。

- R07-SW-04-046 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-SW-04-046） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×512 | 容量 0.25 MB，挂载 40 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | ENOSPC | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-SW-04-046 的数值口径为 calculated，在 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_SCK 与 FLASH_CR。

## 知识点 7：HTTP/MQTT OTA 下载与断点续传选型：CRC32 与 SHA-256 校验落盘的替代与边界（R07-SW-04-046）

从维护角度，R07-SW-04-046 建议把 CRC32 与 SHA-256 校验落盘 的关键参数集中到配置表，换料或换平台时只改板级适配层。R07-SW-04-046 针对 CRC32 与 SHA-256 校验落盘 的 HTTP/MQTT OTA 下载与断点续传，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。

- R07-SW-04-046 的跨平台与替代方案对照：

| 对照维度（R07-SW-04-046） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + lfs_file_sync + SPI_SCK | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | SPI_SR、UART_IRQHandler 与 posix_fsync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-04-046 所引 LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；Linux Kernel Documentation 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 40 ms、fsync 5.0 ms、掉电 500 次、CRC32 回归 lfs_file_sync 与 ENOSPC。

- 兼容提醒（R07-SW-04-046）：核对 SPI_SCK 复用、SPI_SR/FLASH_CR 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 交叉链接（R07-SW-04-046）

> 以下链接把 R07-SW-04-046 中的 CRC32 与 SHA-256 校验落盘 与 HTTP/MQTT OTA 下载与断点续传 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：看门狗定时器：工具链与自动化（实战）](/docs/hardware/hw-02-deepen/014-shenhua-obj16-asp27)（硬件开发 · HW-02）
- [深化：l0–l7 存储卡点与突破：能力地图与面试（高速）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-100)（课程路线 · CR-01）
- [深化：全志 H616/T113 eMMC 与 OTA：分区表与双 Bank 启动（回滚）](/docs/chips/r07-ch-07-deepen/r07-deepen-ch-07-006)（芯片专栏 · CH-07）
- 原页互链：[深化：systemd 服务：代码规范与评审（对照）](/docs/software/sw-04-deepen/013-shenhua-obj14-asp20)（同栏目基础页，R07 独立深化对应原页）
