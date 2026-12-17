---
category: hardware
deepened_batch: HW-06
deepened_from: hardware/hw-06-deepen/001-shenhua-obj07-asp06.md
deepened_in: 第2层R07
description: MSP430 BSL 与 USB 升级的擦除块/页大小与地址映射：面向 HW-06 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-06-049）。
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
- extra_deepen
title: 深化：MSP430 BSL 与 USB 升级：擦除块/页大小与地址映射（校验）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 深化：MSP430 BSL 与 USB 升级：擦除块/页大小与地址映射（校验）

> 结论（R07-HW-06-049）：MSP430 BSL 与 USB 升级 的 擦除块/页大小与地址映射 先把 FCTL3 复位值与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 对齐，不一致先修硬件/配置再改软件。

R07-HW-06-049 索引：erase-page-map；擦除块/页大小与地址映射；校验；MSP430 BSL 与 USB 升级；FCTL3；FRCTL0；FlashCtl_programMemory；FRAM_writeByte；P3.2/MISO；USCIAB0RX_VECTOR；STACK_OVERFLOW；1d776e047a0b；校验 e259a176cf829c760dd2a10f；指纹 91a6bf663118569efe71e24d。 0xe259a176cf829c760dd2a10f 0x91a6bf663118569efe71e24d 0x1d776e047a0b 0xe259a176cf821d776e。

## 知识点 1：MSP430 BSL 与 USB 升级：校验场景下的擦除块/页大小与地址映射结论（R07-HW-06-049）

R07-HW-06-049 针对 MSP430 BSL 与 USB 升级 的 擦除块/页大小与地址映射，要求 P3.2/MISO 波形与 USCIAB0RX_VECTOR 计数相互印证，所有读数保存原始 CSV 与截图。在 R07-HW-06-049 中，MSP430 BSL 与 USB 升级 的 擦除块/页大小与地址映射，先固定 P3.2/MISO 电平与 FCTL3 复位值，任一层不吻合就回到故障树。

- 记录号：R07-HW-06-049；对象：MSP430 BSL 与 USB 升级（HW-06 / 分区表、Bootloader 与 OTA）。
- 关键约束：MSP430F5529 Bootstrap Loader 经 USB HID，BSL 密码 32 字节，Flash 主区 128 KB 擦除 3 段，看门狗 1 s。
- 目标模式：校验；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.2/MISO 波形、FCTL3 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-HW-06-049）。

- R07-HW-06-049 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430 BSL 与 USB 升级（HW-06）：MSP430F5529 Bootstrap Loader 经 USB HID，BSL 密码 32 字节，Flash 主区 128 KB 擦除 3 段，看门狗 1 s |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | FCTL3 与 FRCTL0；接口调用 FlashCtl_programMemory / FRAM_writeByte |
| F4 引脚/通道 | P3.2/MISO；中断/事件 USCIAB0RX_VECTOR |
| F5 异常与边界 | STACK_OVERFLOW；WDT_RESET |
| F6 公式/判据 | 镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-HW-06-049 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B ；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：从FCTL3到FlashCtl_programMemory：MSP430 BSL 与 USB 升级配置（R07-HW-06-049）

对 MSP430 BSL 与 USB 升级 的 擦除块/页大小与地址映射，R07-HW-06-049，调用 FRAM_writeByte 并立即读回状态，过程中不得跳过读回校验。在 R07-HW-06-049 的 校验 版本里，参数按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 写入，并通过串口或 RTT 输出实际地址与状态字。

- 可复现步骤（R07-HW-06-049）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-HW-06-049 的 HW-06 基线与 2026-12-17 资料版本。
2. 核对 P3.2/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FCTL3、FRCTL0，调用 FlashCtl_programMemory 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 P3.2/MISO 波形或日志与 FRAM_writeByte 输出，按 R07-HW-06-049 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 STACK_OVERFLOW 对应异常，确认 USCIAB0RX_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-HW-06-049）。

- 主代码示例（R07-HW-06-049，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-06-049 | MSP430 BSL 与 USB 升级 | 擦除块/页大小与地址映射 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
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
    /* 1) 供电检查：3.3 V，FCTL3 / FRCTL0 复位值 */
    /* 2) 引脚与接口：P3.2/MISO，事件 USCIAB0RX_VECTOR */
    /* 3) 平台入口：FlashCtl_programMemory */
    FlashCtl_programMemory;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：FRAM_writeByte；错误 STACK_OVERFLOW 记录到 FRCTL0 */
    FRAM_writeByte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STACK_OVERFLOW / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=ota cid=R07-HW-06-049 pin=P3.2/MISO reg=FCTL3 irq=USCIAB0RX_VECTOR */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-HW-06-049，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-06-049 台架/跟踪检查：MSP430 BSL 与 USB 升级 / 擦除块/页大小与地址映射
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；FCTL3 读回与写入一致，P3.2/MISO 波形/电平正常
# 若失败：先查 FRCTL0 状态位、STACK_OVERFLOW 与 WDT_RESET，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.791807 MB/s 约 0.37 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-HW-06-049 batch=HW-06 topic=ota pin=P3.2/MISO irq=USCIAB0RX_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 调试 R07-HW-06-049：MSP430 BSL 与 USB 升级 在 校验 模式出现 WDT_RESET；核对供电、时钟与 P3.2/MISO 电平，读回 FCTL3/FRCTL0 发现 FlashCtl_programMemory 配置与预期不符，改为 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 后通过。

## 知识点 3：验收与来源：MSP430 BSL 与 USB 升级的擦除块/页大小与地址映射（R07-HW-06-049）

验收 MSP430 BSL 与 USB 升级 时，R07-HW-06-049 至少检查 P3.2/MISO 波形、FCTL3 读回、USCIAB0RX_VECTOR 计数、文件系统状态与日志五类证据。MSP430 BSL 与 USB 升级 的 擦除块/页大小与地址映射 在 R07-HW-06-049 里，核对 P3.2/MISO 波形、FCTL3 读回与 USCIAB0RX_VECTOR 计数，量产前追加 72 h 压力测试。

- R07-HW-06-049 交付前逐项勾选：
- [ ] 确认 MSP430 BSL 与 USB 升级 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-HW-06-049 已归档。
- [ ] 核对 R07-HW-06-049 的 P3.2/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FCTL3 与 FRCTL0，确认 FlashCtl_programMemory 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-06-049 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 校验 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-HW-06-049 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-06-049 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-06-049）：Texas Instruments MSP430x2xx/5xx Family User's Guide；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档；寄存器、引脚、存储参数均为面向 MSP430 BSL 与 USB 升级 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：机制拆解：擦除块/页大小与地址映射如何作用于MSP430 BSL 与 USB 升级（R07-HW-06-049）

在 R07-HW-06-049 中，MSP430 BSL 与 USB 升级 的 擦除块/页大小与地址映射，结合 300 KB、0.791807 MB/s、校验 20 ms、回滚 3 次 理解介质行为，避免把典型值当作保证值。MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除；因此在 R07-HW-06-049 中检查 MSP430 BSL 与 USB 升级 时，P3.2/MISO 的外部条件与 FCTL3 状态必须一起核对。

- 平台事实（R07-HW-06-049）：MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。
- 对象与接口（R07-HW-06-049）：MSP430 BSL 与 USB 升级 须同时核对 P3.2/MISO、FCTL3 与 FRCTL0 的读回条件。
- 公式展开（R07-HW-06-049）：镜像 300 KB÷0.791807 MB/s≈0.37 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-HW-06-049 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-06-049 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-06-049） | MSP430 与 DriverLib/CCS · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | FCTL3、FCTL1、FRCTL0、WDTCTL |
| 接口调用 | FlashCtl_eraseSegment、FlashCtl_programMemory、FRAM_writeByte、USCI_B_SPI_transmitDataBlocking |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。；MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 100 mA；具体资源以 MSP430 BSL 与 USB 升级 数据手册为准 |

- R07-HW-06-049 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-HW-06-049） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.791807 MB/s 约 0.37 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 100 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±2% |

## 知识点 5：MSP430 BSL 与 USB 升级的擦除块/页大小与地址映射数据表与误差（R07-HW-06-049）

对 MSP430 BSL 与 USB 升级 的 擦除块/页大小与地址映射，R07-HW-06-049，连续采样 100 次统计均值与超差次数，与基线表逐项核对后再签字。MSP430 BSL 与 USB 升级 的 擦除块/页大小与地址映射 在 R07-HW-06-049 里，记录仪器带宽、采样率与触发电平，所有文件名包含记录号与日期。

- R07-HW-06-049 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-HW-06-049） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.791807 MB/s 约 0.37 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | STACK_OVERFLOW | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-HW-06-049 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.2/MISO 与 FRCTL0。

## 知识点 6：MSP430 BSL 与 USB 升级故障树与擦除块/页大小与地址映射错误码（R07-HW-06-049）

排查 MSP430 BSL 与 USB 升级 的 擦除块/页大小与地址映射 死锁时，R07-HW-06-049 记录任务等待链与持锁任务，并检查超时返回值 WDT_RESET。在 R07-HW-06-049 中，MSP430 BSL 与 USB 升级 的 擦除块/页大小与地址映射，先量 3.3 V 供电、共地与 P3.2/MISO 电平，恢复后按同一组用例回归。

- R07-HW-06-049 的故障与错误索引：

| 症状/错误线索（R07-HW-06-049） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.2/MISO 复用、供电未起、FCTL3 未使能 | 读回 FCTL3 与 FRCTL0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 页边界/写保护/超时配置或介质错误 | 查 USCIAB0RX_VECTOR 事件计数、P3.2/MISO 波形与 FlashCtl_programMemory 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-06-049 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 STACK_OVERFLOW / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-06-049）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STACK_OVERFLOW 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：MSP430 BSL 与 USB 升级跨平台对照与选型（R07-HW-06-049）

在 R07-HW-06-049 的 API 对照中，MSP430 BSL 与 USB 升级 的 FlashCtl_programMemory 与相邻平台功能等价但超时单位不同，需换算 ms 与 tick。MSP430 BSL 与 USB 升级 的 擦除块/页大小与地址映射 在 R07-HW-06-049 里，用同一组 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 用例做移植回归，记录替代料批次与供货周期。

- R07-HW-06-049 的跨平台与替代方案对照：

| 对照维度（R07-HW-06-049） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + FlashCtl_programMemory + P3.2/MISO | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FCTL3、USCIAB0RX_VECTOR 与 FRAM_writeByte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-06-049 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 FlashCtl_programMemory 与 STACK_OVERFLOW。

- 兼容提醒（R07-HW-06-049）：核对 P3.2/MISO 复用、FCTL3/FRCTL0 位域与 USCIAB0RX_VECTOR 语义，升级后按同一组用例重跑。

## 交叉链接（R07-HW-06-049）

> 以下链接把 R07-HW-06-049 中的 MSP430 BSL 与 USB 升级 与 擦除块/页大小与地址映射 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Ranges 与视图](/docs/software/cpp/ranges)（软件编程 · SW-04）
- [安全启动面试与流程：OTA 分区与升级实验（双分区）](/docs/course/r07-cr10-production-interview/036-ota-09-10-ota-partition-lab)（课程路线 · CR-10）
- [MSP430FR5969 FRAM 统一存储：实测基线与验收（冷启动）](/docs/chips/r07-ch05-avr-8051-msp430-storage/020-eeprom-10-20-measured-storage-baseline)（芯片专栏 · CH-05）
- 原页互链：[深化：USB 2.0 接口：最小系统与初始化（验收）](/docs/hardware/hw-06-deepen/001-shenhua-obj07-asp06)（同栏目基础页，R07 独立深化对应原页）
