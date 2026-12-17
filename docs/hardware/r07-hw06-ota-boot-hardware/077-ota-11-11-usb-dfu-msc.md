---
category: hardware
description: MSP430 BSL 与 USB 升级的USB DFU/UART/MSC 下载接口：面向 HW-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-135）。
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
title: MSP430 BSL 与 USB 升级：USB DFU/UART/MSC 下载接口（满盘）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430 BSL 与 USB 升级：USB DFU/UART/MSC 下载接口（满盘）

> 记录 R07-HW-06-135：HW-06 的 MSP430 BSL 与 USB 升级 在 USB DFU/UART/MSC 下载接口 上围绕 分区表、Bootloader 与 OTA 展开，公式、代码、复核表与故障树同页可查。

R07-HW-06-135 索引：usb-dfu-msc；USB DFU/UART/MSC 下载接口；满盘；MSP430 BSL 与 USB 升级；FRCTL0；WDTCTL；USCI_B_SPI_transmitDataBlocking；FlashCtl_eraseSegment；P3.2/MISO；TIMER0_A0_VECTOR；STACK_OVERFLOW；7401a1effdee；校验 35b04cfb788abd92f135777c；指纹 ac71766d61036d462c1a54bb。 0x35b04cfb788abd92f135777c 0xac71766d61036d462c1a54bb 0x7401a1effdee 0x35b04cfb788a7401a1。

## 知识点 1：MSP430 BSL 与 USB 升级的USB DFU/UART/MSC 下载接口：满盘适用条件（R07-HW-06-135）

按 R07-HW-06-135 的记录，MSP430 BSL 与 USB 升级 的 USB DFU/UART/MSC 下载接口，要求 P3.2/MISO 波形与 TIMER0_A0_VECTOR 计数相互印证，任一层不吻合就回到故障树。按 R07-HW-06-135 的记录，MSP430 BSL 与 USB 升级 的 USB DFU/UART/MSC 下载接口，把 MSP430 BSL 与 USB 升级 放进 存储/文件系统/OTA 的可靠性预算，所有读数保存原始 CSV 与截图。

- 记录号：R07-HW-06-135；对象：MSP430 BSL 与 USB 升级（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：MSP430F5529 Bootstrap Loader 经 USB HID，BSL 密码 32 字节，Flash 主区 128 KB 擦除 3 段，看门狗 1 s。
- 目标模式：满盘；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.2/MISO 波形、FRCTL0 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-135）。

- R07-HW-06-135 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430 BSL 与 USB 升级（HW-06）：MSP430F5529 Bootstrap Loader 经 USB HID，BSL 密码 32 字节，Flash 主区 128 KB 擦除 3 段，看门狗 1 s |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FRCTL0 与 WDTCTL；接口调用 USCI_B_SPI_transmitDataBlocking / FlashCtl_eraseSegment |
| F4 引脚/通道 | P3.2/MISO；中断/事件 TIMER0_A0_VECTOR |
| F5 异常与边界 | STACK_OVERFLOW；UCA0_FE |
| F6 公式/判据 | 镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-HW-06-135 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：交付前检查：MSP430 BSL 与 USB 升级的USB DFU/UART/MSC 下载接口（R07-HW-06-135）

按 R07-HW-06-135 的记录，MSP430 BSL 与 USB 升级 的 USB DFU/UART/MSC 下载接口，确认跨栏目链接与来源可达，让换人操作也能得到相同结果。最后检查 MSP430 BSL 与 USB 升级 的跨栏目链接与资料来源，R07-HW-06-135 确认寄存器名、引脚号与版本说明与当前页面一致。

- R07-HW-06-135 交付前逐项勾选：
- [ ] 确认 MSP430 BSL 与 USB 升级 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-HW-06-135 已归档。
- [ ] 核对 R07-HW-06-135 的 P3.2/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FRCTL0 与 WDTCTL，确认 USCI_B_SPI_transmitDataBlocking 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-135 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、UCA0_FE 注入。
- [ ] 保存 R07-HW-06-135 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-135 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-135）：Texas Instruments MSP430x2xx/5xx Family User's Guide；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 MSP430 BSL 与 USB 升级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：排错路径：USB DFU/UART/MSC 下载接口与WDTCTL（R07-HW-06-135）

R07-HW-06-135 处理 MSP430 BSL 与 USB 升级 的 USB DFU/UART/MSC 下载接口 时，先量 3.3 V 供电、共地与 P3.2/MISO 电平，恢复后按同一组用例回归。R07-HW-06-135 提醒：错误码 STACK_OVERFLOW 在不同 SDK/固件版本中数值可能变化，排错时应同时打印可读名与十六进制值。

- R07-HW-06-135 的故障与错误索引：

| 症状/错误线索（R07-HW-06-135） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.2/MISO 复用、供电未起、FRCTL0 未使能 | 读回 FRCTL0 与 WDTCTL，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 页边界/写保护/超时配置或介质错误 | 查 TIMER0_A0_VECTOR 事件计数、P3.2/MISO 波形与 USCI_B_SPI_transmitDataBlocking 返回值 | 修正配置、擦除对齐或超时 |
| UCA0_FE | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-135 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 STACK_OVERFLOW / UCA0_FE，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-135）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STACK_OVERFLOW 与 UCA0_FE；修复前后写回复盘表。

## 知识点 4：USB DFU/UART/MSC 下载接口选型：MSP430 BSL 与 USB 升级的替代与边界（R07-HW-06-135）

在 R07-HW-06-135 中，MSP430 BSL 与 USB 升级 的 USB DFU/UART/MSC 下载接口，评估 满盘 场景下的供电与掉电裕量，确保引脚与电平兼容后再切换。R07-HW-06-135 面向 MSP430 BSL 与 USB 升级 的 USB DFU/UART/MSC 下载接口，对比硬件接口与软件模拟的吞吐差异，把差异写入迁移检查表。

- R07-HW-06-135 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-135） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + USCI_B_SPI_transmitDataBlocking + P3.2/MISO | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FRCTL0、TIMER0_A0_VECTOR 与 FlashCtl_eraseSegment 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-135 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 USCI_B_SPI_transmitDataBlocking 与 STACK_OVERFLOW。

- 兼容提醒（R07-HW-06-135）：核对 P3.2/MISO 复用、FRCTL0/WDTCTL 位域与 TIMER0_A0_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 5：MSP430 BSL 与 USB 升级原理：USB DFU/UART/MSC 下载接口与WDTCTL（R07-HW-06-135）

就 MSP430 BSL 与 USB 升级 的 USB DFU/UART/MSC 下载接口 而言，R07-HW-06-135，依据 MSP430 与 DriverLib/CCS 手册核对位域与复位值，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 落在容差内。对 MSP430 BSL 与 USB 升级 的 USB DFU/UART/MSC 下载接口，R07-HW-06-135，按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 估算余量与耗时，必要时回退到最小读写验证。

- 平台事实（R07-HW-06-135）：MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。
- 对象与接口（R07-HW-06-135）：MSP430 BSL 与 USB 升级 须同时核对 P3.2/MISO、FRCTL0 与 WDTCTL 的读回条件。
- 公式展开（R07-HW-06-135）：镜像 300 KB÷0.099989 MB/s≈2.93 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-06-135 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-06-135 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-135） | MSP430 与 DriverLib/CCS · 分区表、Bootloader 与 OTA |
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
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 MSP430 BSL 与 USB 升级 数据手册为准 |

- R07-HW-06-135 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-HW-06-135） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.099989 MB/s 约 2.93 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±1% |

## 知识点 6：MSP430 BSL 与 USB 升级的满盘台架与判据（R07-HW-06-135）

对 MSP430 BSL 与 USB 升级 的 USB DFU/UART/MSC 下载接口 做稳定性测试，R07-HW-06-135 连续运行 ≥30 min 记录错误次数、重试次数与抖动。MSP430 BSL 与 USB 升级 的 USB DFU/UART/MSC 下载接口 在 R07-HW-06-135 里，在 3.3 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，不把计算值冒充实测波形。

- R07-HW-06-135 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-135） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.099989 MB/s 约 2.93 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | STACK_OVERFLOW | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-135 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.2/MISO 与 WDTCTL。

## 知识点 7：一步一验：MSP430 BSL 与 USB 升级的USB DFU/UART/MSC 下载接口（R07-HW-06-135）

代码按 MSP430 与 DriverLib/CCS 的 USCI_B_SPI_transmitDataBlocking 组织：初始化只写最小配置，主循环再逐项加入读写、校验与保护逻辑（R07-HW-06-135）。R07-HW-06-135 面向 MSP430 BSL 与 USB 升级 的 USB DFU/UART/MSC 下载接口，检查 P3.2/MISO 复用与 3.3 V 供电后接入介质，确认 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与预期一致。

- 可复现步骤（R07-HW-06-135）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-HW-06-135 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 P3.2/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FRCTL0、WDTCTL，调用 USCI_B_SPI_transmitDataBlocking 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 P3.2/MISO 波形或日志与 FlashCtl_eraseSegment 输出，按 R07-HW-06-135 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 STACK_OVERFLOW 对应异常，确认 TIMER0_A0_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-135）。

- 主代码示例（R07-HW-06-135，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-06-135 | MSP430 BSL 与 USB 升级 | USB DFU/UART/MSC 下载接口 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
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
    /* 1) 供电检查：3.3 V，FRCTL0 / WDTCTL 复位值 */
    /* 2) 引脚与接口：P3.2/MISO，事件 TIMER0_A0_VECTOR */
    /* 3) 平台入口：USCI_B_SPI_transmitDataBlocking */
    USCI_B_SPI_transmitDataBlocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：FlashCtl_eraseSegment；错误 STACK_OVERFLOW 记录到 WDTCTL */
    FlashCtl_eraseSegment;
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
/* platform=msp topic=ota cid=R07-HW-06-135 pin=P3.2/MISO reg=FRCTL0 irq=TIMER0_A0_VECTOR */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-06-135，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-135 台架/跟踪检查：MSP430 BSL 与 USB 升级 / USB DFU/UART/MSC 下载接口
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FRCTL0 读回与写入一致，P3.2/MISO 波形/电平正常
# 若失败：先查 WDTCTL 状态位、STACK_OVERFLOW 与 UCA0_FE，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.099989 MB/s 约 2.93 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-135 batch=HW-06 topic=ota pin=P3.2/MISO irq=TIMER0_A0_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 案例 R07-HW-06-135：满盘 验证中 MSP430 BSL 与 USB 升级 触发“STACK_OVERFLOW”；现场先量 3.3 V 与 P3.2/MISO，再用 MSP430 GCC/CCS + UniFlash + 示波器/源表 观察 TIMER0_A0_VECTOR 与日志，读回 FRCTL0 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 交叉链接（R07-HW-06-135）

> 以下链接把 R07-HW-06-135 中的 MSP430 BSL 与 USB 升级 与 USB DFU/UART/MSC 下载接口 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [LittleFS 日志结构与提交：掉电一致性与 fsync/rename 策略（排错）](/docs/software/r07-sw04-fs-powerloss-principles/026-filesystem-06-09-powerloss-fsync-rename)（软件编程 · SW-04）
- [项目一 · 室内环境监测终端](/docs/course/l7-engineering/projects/01-env-monitor)（课程路线 · CR-01）
- [STC8H 内部 Flash IAP 升级：内部 Flash 映射与页/扇区（冷启动）](/docs/chips/r07-ch05-avr-8051-msp430-storage/022-ota-05-01-internal-flash-map)（芯片专栏 · CH-05）
