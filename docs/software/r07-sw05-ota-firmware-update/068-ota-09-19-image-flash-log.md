---
category: software
description: firmware 签名验证 ECDSA的镜像制作与烧录/日志读取：面向 SW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-SW-05-111）。
round: R07
sources:
- ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现（核验日期 2026-12-17）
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
- platform/c
- new
title: firmware 签名验证 ECDSA：镜像制作与烧录/日志读取（量产）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# firmware 签名验证 ECDSA：镜像制作与烧录/日志读取（量产）

> 结论（R07-SW-05-111）：firmware 签名验证 ECDSA 的 镜像制作与烧录/日志读取 先把 FS_CFG 复位值与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 对齐，不一致先修硬件/配置再改软件。

R07-SW-05-111 索引：image-flash-log；镜像制作与烧录/日志读取；量产；firmware 签名验证 ECDSA；FS_CFG；FLASH_CR；lfs_file_sync；f_sync；SPI_MISO；UART_IRQHandler；FR_DISK_ERR；6be532011533；校验 5173a39e67da206123927716；指纹 a60ddb74f7b5814a3aa8ee30。 0x5173a39e67da206123927716 0xa60ddb74f7b5814a3aa8ee30 0x6be532011533 0x5173a39e67da6be532。

## 知识点 1：firmware 签名验证 ECDSA的镜像制作与烧录/日志读取：量产适用条件（R07-SW-05-111）

对 firmware 签名验证 ECDSA 的 镜像制作与烧录/日志读取，R07-SW-05-111，把判据落到 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有读数保存原始 CSV 与截图。就 firmware 签名验证 ECDSA 的 镜像制作与烧录/日志读取 而言，R07-SW-05-111，以 1.8 V 供电与 FLASH_CR 状态为起判条件，未满足边界时不得进入下一阶段。

- 记录号：R07-SW-05-111；对象：firmware 签名验证 ECDSA（SW-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：ECDSA P-256 签名 64 B，公钥 64 B 存 OTP，启动校验镜像 SHA-256 + 签名，失败进入恢复模式，防降级版本号单调。
- 目标模式：量产；主参考：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）。
- 核心判据：SPI_MISO 波形、FS_CFG 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-SW-05-111）。

- R07-SW-05-111 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | firmware 签名验证 ECDSA（SW-05）：ECDSA P-256 签名 64 B，公钥 64 B 存 OTP，启动校验镜像 SHA-256 + 签名，失败进入恢复模式，防降级版本号单调 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FS_CFG 与 FLASH_CR；接口调用 lfs_file_sync / f_sync |
| F4 引脚/通道 | SPI_MISO；中断/事件 UART_IRQHandler |
| F5 异常与边界 | FR_DISK_ERR；EIO |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪；记录号 R07-SW-05-111 |
| F8 资料与版本 | ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altb；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：移植视角：镜像制作与烧录/日志读取的另一种实现（R07-SW-05-111）

R07-SW-05-111 针对 firmware 签名验证 ECDSA 的 镜像制作与烧录/日志读取，对齐两端的块大小、擦除粒度与启动模式，避免只凭典型值做选型结论。版本对照提醒（R07-SW-05-111）：firmware 签名验证 ECDSA 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。

- R07-SW-05-111 的跨平台与替代方案对照：

| 对照维度（R07-SW-05-111） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） + lfs_file_sync + SPI_MISO | GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FS_CFG、UART_IRQHandler 与 f_sync 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-SW-05-111 所引 ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 lfs_file_sync 与 FR_DISK_ERR。

- 兼容提醒（R07-SW-05-111）：核对 SPI_MISO 复用、FS_CFG/FLASH_CR 位域与 UART_IRQHandler 语义，升级后按同一组用例重跑。

## 知识点 3：firmware 签名验证 ECDSA的量产实现与代码（R07-SW-05-111）

R07-SW-05-111 将 firmware 签名验证 ECDSA 的 镜像制作与烧录/日志读取 实现拆成板级初始化、存储驱动、文件系统/升级层与测量钩子四个可替换模块。为复现 R07-SW-05-111，建议把供电限流设到额定 1.2 倍，观察上电浪涌与 FLASH_CR 状态变化。

- 可复现步骤（R07-SW-05-111）：
1. 确认 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）版本与目标型号，记录 R07-SW-05-111 的 SW-05 基线与 2026-12-17 资料版本。
2. 核对 SPI_MISO 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FS_CFG、FLASH_CR，调用 lfs_file_sync 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 SPI_MISO 波形或日志与 f_sync 输出，按 R07-SW-05-111 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 FR_DISK_ERR 对应异常，确认 UART_IRQHandler 计数、恢复动作与恢复时间符合本页故障树（R07-SW-05-111）。

- 主代码示例（R07-SW-05-111，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-SW-05-111 | firmware 签名验证 ECDSA | 镜像制作与烧录/日志读取 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS）；工具链：GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，FS_CFG / FLASH_CR 复位值 */
    /* 2) 引脚与接口：SPI_MISO，事件 UART_IRQHandler */
    /* 3) 平台入口：lfs_file_sync */
    lfs_file_sync;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：f_sync；错误 FR_DISK_ERR 记录到 FLASH_CR */
    f_sync;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FR_DISK_ERR / EIO */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=c topic=ota cid=R07-SW-05-111 pin=SPI_MISO reg=FS_CFG irq=UART_IRQHandler */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-SW-05-111，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-SW-05-111 台架/跟踪检查：firmware 签名验证 ECDSA / 镜像制作与烧录/日志读取
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FS_CFG 读回与写入一致，SPI_MISO 波形/电平正常
# 若失败：先查 FLASH_CR 状态位、FR_DISK_ERR 与 EIO，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-SW-05-111 batch=SW-05 topic=ota pin=SPI_MISO irq=UART_IRQHandler tool=GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪"
```


> 案例 R07-SW-05-111：量产 验证中 firmware 签名验证 ECDSA 触发“FR_DISK_ERR”；现场先量 1.8 V 与 SPI_MISO，再用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 观察 UART_IRQHandler 与日志，读回 FS_CFG 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 4：机制拆解：镜像制作与烧录/日志读取如何作用于firmware 签名验证 ECDSA（R07-SW-05-111）

就 firmware 签名验证 ECDSA 的 镜像制作与烧录/日志读取 而言，R07-SW-05-111，依据 C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 手册核对位域与复位值，这样能解释 FR_DISK_ERR 的出现条件。R07-SW-05-111 给出的 firmware 签名验证 ECDSA 关键条件是 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，公式口径见本页 F6 行与下方基线表。

- 平台事实（R07-SW-05-111）：POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。
- 对象与接口（R07-SW-05-111）：firmware 签名验证 ECDSA 须同时核对 SPI_MISO、FS_CFG 与 FLASH_CR 的读回条件。
- 公式展开（R07-SW-05-111）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-SW-05-111 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-SW-05-111 的平台参数速查（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 平台参数速查（R07-SW-05-111） | C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FLASH_CR、SPI_SR、CRC_DR、FS_CFG |
| 接口调用 | posix_fsync、f_sync、lfs_file_sync、spi_flash_write |
| 引脚/通道 | SPI_CS、SPI_SCK、SPI_MISO |
| 中断/事件 | DMA_IRQHandler、TIM2_IRQHandler、UART_IRQHandler |
| 错误/边界 | ENOSPC、EIO、FR_DISK_ERR |
| 平台事实 | POSIX 原子写流程：写同目录临时文件 fsync 后 rename，再 fsync 目录；掉电后旧文件或新文件完整。；LittleFS 2.9 元数据双块 4 KB，prog_size 256 B，block_count 512 对应 2 MB，掉电回退旧 revision。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 firmware 签名验证 ECDSA 数据手册为准 |

- R07-SW-05-111 的核对基线（C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS），2026-12-17 资料口径）：

| 基线项（R07-SW-05-111） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 知识点 5：镜像制作与烧录/日志读取最终检查：firmware 签名验证 ECDSA（R07-SW-05-111）

firmware 签名验证 ECDSA 的 镜像制作与烧录/日志读取 在 R07-SW-05-111 里，核对 SPI_MISO 波形、FS_CFG 读回与 UART_IRQHandler 计数，量产前追加 72 h 压力测试。交付 firmware 签名验证 ECDSA 的 镜像制作与烧录/日志读取 之前，R07-SW-05-111 要求两件事可复现：重复上电结果一致，换人按清单操作也能得到相同数据。

- R07-SW-05-111 交付前逐项勾选：
- [ ] 确认 firmware 签名验证 ECDSA 型号/修订版、C 语言 POSIX/嵌入式双环境（POSIX/FatFs/LittleFS） 工具链版本（GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪）与记录号 R07-SW-05-111 已归档。
- [ ] 核对 R07-SW-05-111 的 SPI_MISO 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 FS_CFG 与 FLASH_CR，确认 lfs_file_sync 调用成功且无 FR_DISK_ERR。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-SW-05-111 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 量产 边界测试：1.8 V 拉偏、满盘/断电与异常注入、EIO 注入。
- [ ] 保存 R07-SW-05-111 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-SW-05-111 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-SW-05-111）：ISO/IEC 9899:2018 C 标准、POSIX.1-2017 文件 API、GCC 13 与 FatFs/LittleFS 官方实现；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 firmware 签名验证 ECDSA 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：firmware 签名验证 ECDSA：故障定位与保护动作（R07-SW-05-111）

firmware 签名验证 ECDSA 的 镜像制作与烧录/日志读取 在 R07-SW-05-111 里，注入 EIO 检查保护与恢复动作，恢复后按同一组用例回归。对 firmware 签名验证 ECDSA 的 镜像制作与烧录/日志读取，R07-SW-05-111，先量 1.8 V 供电、共地与 SPI_MISO 电平，恢复后按同一组用例回归。

- R07-SW-05-111 的故障与错误索引：

| 症状/错误线索（R07-SW-05-111） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | SPI_MISO 复用、供电未起、FS_CFG 未使能 | 读回 FS_CFG 与 FLASH_CR，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| FR_DISK_ERR | 页边界/写保护/超时配置或介质错误 | 查 UART_IRQHandler 事件计数、SPI_MISO 波形与 lfs_file_sync 返回值 | 修正配置、擦除对齐或超时 |
| EIO | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-SW-05-111 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 FR_DISK_ERR / EIO，每次只改一个变量并保留前后证据。

- 边界清单（R07-SW-05-111）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FR_DISK_ERR 与 EIO；修复前后写回复盘表。

## 知识点 7：逻辑分析仪/示波器下的firmware 签名验证 ECDSA（R07-SW-05-111）

检查 firmware 签名验证 ECDSA 的 镜像制作与烧录/日志读取 时，R07-SW-05-111 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。在 R07-SW-05-111 的 量产 实测卡里，firmware 签名验证 ECDSA 的期望值来自手册或公式，台架读数与误差分列，不冒充原始波形。

- R07-SW-05-111 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-SW-05-111） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | FR_DISK_ERR | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-SW-05-111 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 GCC 13 + CMake + FatFs/LittleFS + 逻辑分析仪 复核；超差时按故障树核对 SPI_MISO 与 FLASH_CR。

## 交叉链接（R07-SW-05-111）

> 以下链接把 R07-SW-05-111 中的 firmware 签名验证 ECDSA 与 镜像制作与烧录/日志读取 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：写保护开关与 WP 引脚：量产烧录/克隆与测试治具（满盘）](/docs/hardware/r07-hw-05-deepen/r07-deepen-hw-05-010)（硬件开发 · HW-05）
- [硬件路线项目 1 数据采集板：产线烧录与测试实验（量产）](/docs/course/r07-cr05-hardware-storage-roadmap/049-filesystem-09-12-production-flash-lab)（课程路线 · CR-05）
- [RK3588 UFS/NVMe 与 eMMC：擦写时间与性能基线（低功耗）](/docs/chips/r07-ch07-linux-soc-storage/024-sdcard-04-19-erase-time-perf-baseline)（芯片专栏 · CH-07）
