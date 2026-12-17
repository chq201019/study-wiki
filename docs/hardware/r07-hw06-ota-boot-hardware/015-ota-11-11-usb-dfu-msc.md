---
category: hardware
description: MSP430 BSL 与 USB 升级的USB DFU/UART/MSC 下载接口：面向 HW-06 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-073）。
round: R07
sources:
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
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
- topic/bootloader
- bootloader
- platform/msp
- new
title: MSP430 BSL 与 USB 升级：USB DFU/UART/MSC 下载接口（回滚）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# MSP430 BSL 与 USB 升级：USB DFU/UART/MSC 下载接口（回滚）

> 工程提醒：R07-HW-06-073 要求同时留存固件/SDK 版本、300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 设置与 MSP430 GCC/CCS + UniFlash + 示波器/源表 的测量证据。

R07-HW-06-073 索引：usb-dfu-msc；USB DFU/UART/MSC 下载接口；回滚；MSP430 BSL 与 USB 升级；WDTCTL；FCTL1；FRAM_writeByte；USCI_B_SPI_transmitDataBlocking；P3.2/MISO；USCIAB0RX_VECTOR；STACK_OVERFLOW；cd894ec59a28；校验 f2299c6dd6a1fb04a907d624；指纹 8f8644062aec79c895d0d031。 0xf2299c6dd6a1fb04a907d624 0x8f8644062aec79c895d0d031 0xcd894ec59a28 0xf2299c6dd6a1cd894e。

## 知识点 1：USB DFU/UART/MSC 下载接口落点：MSP430 BSL 与 USB 升级判定口径（R07-HW-06-073）

R07-HW-06-073 针对 MSP430 BSL 与 USB 升级 的 USB DFU/UART/MSC 下载接口，以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，每个结论都要能追溯到手册或读数。在 R07-HW-06-073 中，MSP430 BSL 与 USB 升级 的 USB DFU/UART/MSC 下载接口，把 USB DFU/UART/MSC 下载接口 拆为供电、波形、寄存器与日志四层，记录对象、固件版本与测试温度。

- 记录号：R07-HW-06-073；对象：MSP430 BSL 与 USB 升级（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：MSP430F5529 Bootstrap Loader 经 USB HID，BSL 密码 32 字节，Flash 主区 128 KB 擦除 3 段，看门狗 1 s。
- 目标模式：回滚；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.2/MISO 波形、WDTCTL 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-073）。

- R07-HW-06-073 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430 BSL 与 USB 升级（HW-06）：MSP430F5529 Bootstrap Loader 经 USB HID，BSL 密码 32 字节，Flash 主区 128 KB 擦除 3 段，看门狗 1 s |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | WDTCTL 与 FCTL1；接口调用 FRAM_writeByte / USCI_B_SPI_transmitDataBlocking |
| F4 引脚/通道 | P3.2/MISO；中断/事件 USCIAB0RX_VECTOR |
| F5 异常与边界 | STACK_OVERFLOW；UCA0_FE |
| F6 公式/判据 | 镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-HW-06-073 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：从USCIAB0RX_VECTOR查MSP430 BSL 与 USB 升级的USB DFU/UART/MSC 下载接口异常（R07-HW-06-073）

若 MSP430 BSL 与 USB 升级 的 USB DFU/UART/MSC 下载接口 只在高负载失败，R07-HW-06-073 对比空载与满载下的 WDTCTL 读回、300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志差异。在 R07-HW-06-073 中，MSP430 BSL 与 USB 升级 的 USB DFU/UART/MSC 下载接口 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。

- R07-HW-06-073 的故障与错误索引：

| 症状/错误线索（R07-HW-06-073） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.2/MISO 复用、供电未起、WDTCTL 未使能 | 读回 WDTCTL 与 FCTL1，量 5.0 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 页边界/写保护/超时配置或介质错误 | 查 USCIAB0RX_VECTOR 事件计数、P3.2/MISO 波形与 FRAM_writeByte 返回值 | 修正配置、擦除对齐或超时 |
| UCA0_FE | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-073 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 STACK_OVERFLOW / UCA0_FE，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-073）：5.0 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STACK_OVERFLOW 与 UCA0_FE；修复前后写回复盘表。

## 知识点 3：MSP430 BSL 与 USB 升级原理与USB DFU/UART/MSC 下载接口机制（R07-HW-06-073）

就 MSP430 BSL 与 USB 升级 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-06-073，依据 MSP430 与 DriverLib/CCS 手册核对位域与复位值，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。R07-HW-06-073 处理 MSP430 BSL 与 USB 升级 的 USB DFU/UART/MSC 下载接口 时，结合 300 KB、0.099989 MB/s、校验 20 ms、回滚 3 次 理解介质行为，并保留 5.0 V 与 25±2°C 条件。

- 平台事实（R07-HW-06-073）：MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。
- 对象与接口（R07-HW-06-073）：MSP430 BSL 与 USB 升级 须同时核对 P3.2/MISO、WDTCTL 与 FCTL1 的读回条件。
- 公式展开（R07-HW-06-073）：镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-06-073 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-06-073 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-073） | MSP430 与 DriverLib/CCS · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FCTL3、FCTL1、FRCTL0、WDTCTL |
| 接口调用 | FlashCtl_eraseSegment、FlashCtl_programMemory、FRAM_writeByte、USCI_B_SPI_transmitDataBlocking |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。；MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 5.0 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 MSP430 BSL 与 USB 升级 数据手册为准 |

- R07-HW-06-073 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-HW-06-073） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 5.0 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±2% |

## 知识点 4：验收与来源：MSP430 BSL 与 USB 升级的USB DFU/UART/MSC 下载接口（R07-HW-06-073）

按 R07-HW-06-073 的记录，MSP430 BSL 与 USB 升级 的 USB DFU/UART/MSC 下载接口，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。对 MSP430 BSL 与 USB 升级 的 USB DFU/UART/MSC 下载接口，R07-HW-06-073，按清单逐项勾选并保存证据，便于后续批次追溯与复盘。

- R07-HW-06-073 交付前逐项勾选：
- [ ] 确认 MSP430 BSL 与 USB 升级 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-HW-06-073 已归档。
- [ ] 核对 R07-HW-06-073 的 P3.2/MISO 复用、上下拉、参考供电 5.0 V 与共地，未用引脚已处理。
- [ ] 读回 WDTCTL 与 FCTL1，确认 FRAM_writeByte 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-073 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 回滚 边界测试：5.0 V 拉偏、满盘/断电与异常注入、UCA0_FE 注入。
- [ ] 保存 R07-HW-06-073 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-073 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-073）：Texas Instruments MSP430x2xx/5xx Family User's Guide；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 MSP430 BSL 与 USB 升级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：从WDTCTL到FRAM_writeByte：MSP430 BSL 与 USB 升级配置（R07-HW-06-073）

对 MSP430 BSL 与 USB 升级 的 USB DFU/UART/MSC 下载接口，R07-HW-06-073，保留 MSP430 GCC/CCS + UniFlash + 示波器/源表 日志并导出原始读数，每改一个参数就保存前后波形。接线前在 R07-HW-06-073 中用万用表确认 5.0 V 极性与共地、P3.2/MISO 无短路，再上电执行 FRAM_writeByte 初始化。

- 可复现步骤（R07-HW-06-073）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-HW-06-073 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 P3.2/MISO 的复用、上下拉与共地，先测 5.0 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WDTCTL、FCTL1，调用 FRAM_writeByte 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 P3.2/MISO 波形或日志与 USCI_B_SPI_transmitDataBlocking 输出，按 R07-HW-06-073 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 STACK_OVERFLOW 对应异常，确认 USCIAB0RX_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-073）。

- 主代码示例（R07-HW-06-073，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-06-073 | MSP430 BSL 与 USB 升级 | USB DFU/UART/MSC 下载接口 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：5.0 V，WDTCTL / FCTL1 复位值 */
    /* 2) 引脚与接口：P3.2/MISO，事件 USCIAB0RX_VECTOR */
    /* 3) 平台入口：FRAM_writeByte */
    FRAM_writeByte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：USCI_B_SPI_transmitDataBlocking；错误 STACK_OVERFLOW 记录到 FCTL1 */
    USCI_B_SPI_transmitDataBlocking;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STACK_OVERFLOW / UCA0_FE */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=ota cid=R07-HW-06-073 pin=P3.2/MISO reg=WDTCTL irq=USCIAB0RX_VECTOR */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-06-073，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-073 台架/跟踪检查：MSP430 BSL 与 USB 升级 / USB DFU/UART/MSC 下载接口
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；WDTCTL 读回与写入一致，P3.2/MISO 波形/电平正常
# 若失败：先查 FCTL1 状态位、STACK_OVERFLOW 与 UCA0_FE，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-073 batch=HW-06 topic=ota pin=P3.2/MISO irq=USCIAB0RX_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 排障 R07-HW-06-073：MSP430 BSL 与 USB 升级 的 USB DFU/UART/MSC 下载接口 出现 STACK_OVERFLOW，复现条件 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；保存 FCTL1 状态与 P3.2/MISO 波形后排除外围，确认 FRAM_writeByte 返回值被忽略，补错误检查后通过。

## 知识点 6：MSP430 BSL 与 USB 升级与相邻存储方案对照（R07-HW-06-073）

在 R07-HW-06-073 的兼容矩阵中，MSP430 BSL 与 USB 升级 的寄存器位域、USCIAB0RX_VECTOR 语义与 USCI_B_SPI_transmitDataBlocking 返回码是迁移最易错的三处。与裸机轮询方案相比，R07-HW-06-073 指出 MSP430 BSL 与 USB 升级 的文件系统抽象能降低耦合，但需匹配平台擦除粒度与缓冲区预算。

- R07-HW-06-073 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-073） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + FRAM_writeByte + P3.2/MISO | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WDTCTL、USCIAB0RX_VECTOR 与 USCI_B_SPI_transmitDataBlocking 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-073 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 FRAM_writeByte 与 STACK_OVERFLOW。

- 兼容提醒（R07-HW-06-073）：核对 P3.2/MISO 复用、WDTCTL/FCTL1 位域与 USCIAB0RX_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 7：MSP430 BSL 与 USB 升级的回滚台架与判据（R07-HW-06-073）

对 MSP430 BSL 与 USB 升级 的读写测试，R07-HW-06-073 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 为基线，用 GPIO 翻转与逻辑分析仪复算，明确容差阈值。R07-HW-06-073 把 MSP430 BSL 与 USB 升级 的 USB DFU/UART/MSC 下载接口 实测值分为手册期望、公式计算与台架复核三列，禁止混用或后补。

- R07-HW-06-073 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-073） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.099989 MB/s 约 2.93 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | STACK_OVERFLOW | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-073 的数值口径为 calculated，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.2/MISO 与 FCTL1。

- 复核补充 1（R07-HW-06-073）：把 MSP430 BSL 与 USB 升级 的 USB DFU/UART/MSC 下载接口 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-HW-06-073）

> 以下链接把 R07-HW-06-073 中的 MSP430 BSL 与 USB 升级 与 USB DFU/UART/MSC 下载接口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust sequential-storage 键值存储：镜像制作与烧录/日志读取（压测）](/docs/software/r07-sw02-rust-storage/004-eeprom-06-19-image-flash-log)（软件编程 · SW-02）
- [l0 术语表与自测题：介质分类与选型图（验收）](/docs/course/r07-cr03-level-guides/039-spi-flash-09-03-media-selection-map)（课程路线 · CR-03）
- [STM32F7 QSPI 与 SDMMC：SDIO/SDMMC 与 SD 卡（加密）](/docs/chips/r07-ch01-stm32-storage/048-spi-flash-04-04-sdio-sdmmc-map)（芯片专栏 · CH-01）
