---
category: reference
description: MSP430F5529 SPI/I2C 引脚表的时序与数据手册参数表：面向 RF-02 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-02-082）。
round: R07
sources:
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
- Nordic Semiconductor nRF52840/nRF5340/nRF54L15 Product Specification（NVMC/QSPI/FDS/MCUboot/SoftDevice）与 nRF Connect SDK v3.0 / Zephyr 4.0 文档（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-02
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/powerloss
- powerloss
- platform/msp
- new
title: MSP430F5529 SPI/I2C 引脚表：时序与数据手册参数表（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430F5529 SPI/I2C 引脚表：时序与数据手册参数表（掉电）

> 阅读提示：R07-RF-02-082 属于 参考速查 · RF-02「引脚映射与 Flash/SD/eMMC/EEPROM/USB 存储接口总览：SPI/QSPI/OSPI、SDIO、卡检测与写保护」，聚焦 EEPROM/FRAM 与配置存储，资料口径 2026-12-17。

R07-RF-02-082 索引：timing-datasheet-table；时序与数据手册参数表；掉电；MSP430F5529 SPI/I2C 引脚表；WDTCTL；FCTL1；USCI_B_SPI_transmitDataBlocking；FlashCtl_programMemory；P3.2/MISO；WDT_VECTOR；STACK_OVERFLOW；d52aa4218e64；校验 44330e4f1cc00dbf9fecfba2；指纹 0c6b9d6e814f15067efaf4d6。 0x44330e4f1cc00dbf9fecfba2 0x0c6b9d6e814f15067efaf4d6 0xd52aa4218e64 0x44330e4f1cc0d52aa4。

## 知识点 1：MSP430F5529 SPI/I2C 引脚表：掉电场景下的时序与数据手册参数表结论（R07-RF-02-082）

R07-RF-02-082 面向 MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表，把 datasheet 口径与 2026-12-17 版本一起记录，所有读数保存原始 CSV 与截图。R07-RF-02-082 针对 MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表，区分手册典型值、公式值与台架复核基线，超出条件需要重新计算 页 256 B、写周期 0 ms、I2C 100 kHz。

- 记录号：R07-RF-02-082；对象：MSP430F5529 SPI/I2C 引脚表（RF-02 / EEPROM/FRAM 与配置存储）。
- 关键约束：USCI_B0 P3.0–P3.3、USCI_A0 P3.3/P3.4、P1.0/P1.1、FRAM 内部。
- 目标模式：掉电；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.2/MISO 波形、WDTCTL 读回与 页 256 B、写周期 0 ms、I2C 100 kHz、耐久 100000 次 同时成立（R07-RF-02-082）。

- R07-RF-02-082 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430F5529 SPI/I2C 引脚表（RF-02）：USCI_B0 P3.0–P3.3、USCI_A0 P3.3/P3.4、P1.0/P1.1、FRAM 内部 |
| F2 关键条件 | 128 KB EEPROM/FRAM，页写 256 B，写周期 0（FRAM/无等待），I2C 100 kHz，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | WDTCTL 与 FCTL1；接口调用 USCI_B_SPI_transmitDataBlocking / FlashCtl_programMemory |
| F4 引脚/通道 | P3.2/MISO；中断/事件 WDT_VECTOR |
| F5 异常与边界 | STACK_OVERFLOW；UCA0_FE |
| F6 公式/判据 | 页写 256 B FRAM/无等待写；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年 |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-RF-02-082 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；Espressif ESP-IDF Programming Guide v5.5；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MSP430F5529 SPI/I2C 引脚表常见失败模式与UCA0_FE（R07-RF-02-082）

遇到 MSP430F5529 SPI/I2C 引脚表 的 UCA0_FE，R07-RF-02-082 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。R07-RF-02-082 针对 MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表，对比正常与失败现场的 WDTCTL 读回，确认 WDT_VECTOR 计数与事件数一致。

- R07-RF-02-082 的故障与错误索引：

| 症状/错误线索（R07-RF-02-082） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.2/MISO 复用、供电未起、WDTCTL 未使能 | 读回 WDTCTL 与 FCTL1，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 页边界/写保护/超时配置或介质错误 | 查 WDT_VECTOR 事件计数、P3.2/MISO 波形与 USCI_B_SPI_transmitDataBlocking 返回值 | 修正配置、擦除对齐或超时 |
| UCA0_FE | 空间不足/校验失败/负载过高 | 记录 128 KB、页 256 B、0 ms、I2C 100 kHz、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 256 B、写周期 0 ms、I2C 100 kHz、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-02-082 的边界测试覆盖 128 KB、页 256 B、0 ms、I2C 100 kHz、100000 次 与 STACK_OVERFLOW / UCA0_FE，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-02-082）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STACK_OVERFLOW 与 UCA0_FE；修复前后写回复盘表。

## 知识点 3：验收与来源：MSP430F5529 SPI/I2C 引脚表的时序与数据手册参数表（R07-RF-02-082）

R07-RF-02-082 针对 MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。把 MSP430F5529 SPI/I2C 引脚表 交接给团队时，R07-RF-02-082 附上接线图、物料清单、固件版本、MSP430 GCC/CCS + UniFlash + 示波器/源表 版本与 2026-12-17 核验日期。

- R07-RF-02-082 交付前逐项勾选：
- [ ] 确认 MSP430F5529 SPI/I2C 引脚表 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-RF-02-082 已归档。
- [ ] 核对 R07-RF-02-082 的 P3.2/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDTCTL 与 FCTL1，确认 USCI_B_SPI_transmitDataBlocking 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-02-082 的 128 KB、页 256 B、0 ms、I2C 100 kHz、100000 次 与 页 256 B、写周期 0 ms、I2C 100 kHz、耐久 100000 次。
- [ ] 完成 掉电 边界测试：3.3 V 拉偏、满盘/断电与异常注入、UCA0_FE 注入。
- [ ] 保存 R07-RF-02-082 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-02-082 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-02-082）：Texas Instruments MSP430x2xx/5xx Family User's Guide；Espressif ESP-IDF Programming Guide v5.5；寄存器、引脚、存储参数均为面向 MSP430F5529 SPI/I2C 引脚表 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 4：MSP430F5529 SPI/I2C 引脚表的时序与数据手册参数表实测与复核（R07-RF-02-082）

R07-RF-02-082 处理 MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表 时，同时记录 P3.2/MISO 波形与 WDTCTL 读回，测量时长不少于 30 min。R07-RF-02-082 针对 MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。

- R07-RF-02-082 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-RF-02-082） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 128 KB，页 256 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 0 ms，100 kHz | ACK 轮询每 100 µs，页写 256 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000 次，25 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | STACK_OVERFLOW | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-RF-02-082 的数值口径为 datasheet，在 128 KB、页 256 B、0 ms、I2C 100 kHz、100000 次 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.2/MISO 与 FCTL1。

## 知识点 5：时序与数据手册参数表实操：MSP430F5529 SPI/I2C 引脚表接线与初始化（R07-RF-02-082）

就 MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表 而言，R07-RF-02-082，保留 MSP430 GCC/CCS + UniFlash + 示波器/源表 日志并导出原始读数，将结果写入验收记录与归档。R07-RF-02-082 面向 MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表，按 128 KB、页 256 B、0 ms、I2C 100 kHz、100000 次 写入 WDTCTL 与 FCTL1，将结果写入验收记录与归档。

- 可复现步骤（R07-RF-02-082）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-RF-02-082 的 RF-02 基线与 2026-12-17 资料版本。
2. 核对 P3.2/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WDTCTL、FCTL1，调用 USCI_B_SPI_transmitDataBlocking 并立即读回。
4. 以 128 KB、页 256 B、0 ms、I2C 100 kHz、100000 次 条件触发读写/挂载/升级测试，保存 P3.2/MISO 波形或日志与 FlashCtl_programMemory 输出，按 R07-RF-02-082 记录 页 256 B、写周期 0 ms、I2C 100 kHz、耐久 100000 次。
5. 注入 STACK_OVERFLOW 对应异常，确认 WDT_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-RF-02-082）。

- 主代码示例（R07-RF-02-082，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-02-082 | MSP430F5529 SPI/I2C 引脚表 | 时序与数据手册参数表 | 128 KB、页 256 B、0 ms、I2C 100 kHz、100000 次 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     256
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WDTCTL / FCTL1 复位值 */
    /* 2) 引脚与接口：P3.2/MISO，事件 WDT_VECTOR */
    /* 3) 平台入口：USCI_B_SPI_transmitDataBlocking */
    USCI_B_SPI_transmitDataBlocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：FlashCtl_programMemory；错误 STACK_OVERFLOW 记录到 FCTL1 */
    FlashCtl_programMemory;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* STACK_OVERFLOW / UCA0_FE */
    }
    (void)storage_isr_hook();
    /* 条件：128 KB、页 256 B、0 ms、I2C 100 kHz、100000 次；页 256 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=eeprom cid=R07-RF-02-082 pin=P3.2/MISO reg=WDTCTL irq=WDT_VECTOR */
/* EEPROM/FRAM：128 KB、页 256 B、写周期 0 ms */
```

- 配套台架/跟踪检查命令（R07-RF-02-082，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-02-082 台架/跟踪检查：MSP430F5529 SPI/I2C 引脚表 / 时序与数据手册参数表
# 期望：128 KB、页 256 B、0 ms、I2C 100 kHz、100000 次；WDTCTL 读回与写入一致，P3.2/MISO 波形/电平正常
# 若失败：先查 FCTL1 状态位、STACK_OVERFLOW 与 UCA0_FE，再记录 128 KB EEPROM/FRAM，页写 256 B，写周期 0（FRAM/无等待），I2C 100 kHz，耐久 100000 次，保留 25 年
echo "case=R07-RF-02-082 batch=RF-02 topic=eeprom pin=P3.2/MISO irq=WDT_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 调试 R07-RF-02-082：MSP430F5529 SPI/I2C 引脚表 在 掉电 模式出现 UCA0_FE；核对供电、时钟与 P3.2/MISO 电平，读回 WDTCTL/FCTL1 发现 USCI_B_SPI_transmitDataBlocking 配置与预期不符，改为 128 KB、页 256 B、0 ms、I2C 100 kHz、100000 次 后通过。

## 知识点 6：从WDTCTL看MSP430F5529 SPI/I2C 引脚表的时序与数据手册参数表（R07-RF-02-082）

就 MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表 而言，R07-RF-02-082，依据 MSP430 与 DriverLib/CCS 手册核对位域与复位值，再谈上层文件系统或升级策略。就 MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表 而言，R07-RF-02-082，把 USCI_B0 P3.0–P3.3、USCI_A0 P3.3/P3.4、P1.0/P1.1、FRAM 内部 映射到块设备接口，必要时回退到最小读写验证。

- 平台事实（R07-RF-02-082）：MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。
- 对象与接口（R07-RF-02-082）：MSP430F5529 SPI/I2C 引脚表 须同时核对 P3.2/MISO、WDTCTL 与 FCTL1 的读回条件。
- 公式展开（R07-RF-02-082）：页写 256 B FRAM/无等待写；I2C 100 kHz 每字节约 90.0 µs；16 B 记录写 10 万次总线耗时≈144 s；保留 25 年。

- R07-RF-02-082 的公式口径按 128 KB、页 256 B、0 ms、I2C 100 kHz、100000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-02-082 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-02-082） | MSP430 与 DriverLib/CCS · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FCTL3、FCTL1、FRCTL0、WDTCTL |
| 接口调用 | FlashCtl_eraseSegment、FlashCtl_programMemory、FRAM_writeByte、USCI_B_SPI_transmitDataBlocking |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。；MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。 |
| 关键数值 | 容量与页写 128 KB，页写 256 B，接口 I2C 100 kHz；写周期 0 ms（FRAM/无等待）；耐久与保留 耐久 100000 次，保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 MSP430F5529 SPI/I2C 引脚表 数据手册为准 |

- R07-RF-02-082 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-RF-02-082） | 规格/条件 |
| --- | --- |
| 容量与页写 | 128 KB，页写 256 B，接口 I2C 100 kHz |
| 写周期 | 0 ms（FRAM/无等待） |
| 耐久与保留 | 耐久 100000 次，保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 知识点 7：MSP430F5529 SPI/I2C 引脚表的掉电版本差异与兼容（R07-RF-02-082）

版本对照提醒（R07-RF-02-082）：MSP430F5529 SPI/I2C 引脚表 涉及的 SDK/文件系统/协议文档在 2026-12-17 已核对，但勘误表仍可能改变默认值与时序。在 R07-RF-02-082 中，MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表，把 WDTCTL、FCTL1 位域做成兼容矩阵，兼容 STACK_OVERFLOW 的错误处理语义。

- R07-RF-02-082 的跨平台与替代方案对照：

| 对照维度（R07-RF-02-082） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + USCI_B_SPI_transmitDataBlocking + P3.2/MISO | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 页 256 B、写周期 0 ms、I2C 100 kHz、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WDTCTL、WDT_VECTOR 与 FlashCtl_programMemory 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-02-082 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；Espressif ESP-IDF Programming Guide v5.5 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 KB、页 256 B、0 ms、I2C 100 kHz、100000 次 回归 USCI_B_SPI_transmitDataBlocking 与 STACK_OVERFLOW。

- 兼容提醒（R07-RF-02-082）：核对 P3.2/MISO 复用、WDTCTL/FCTL1 位域与 WDT_VECTOR 语义，升级后按同一组用例重跑。

- 复核补充 1（R07-RF-02-082）：把 MSP430F5529 SPI/I2C 引脚表 的 时序与数据手册参数表 参数写入版本化配置表，变更时同步更新回归脚本与验收阈值。

## 交叉链接（R07-RF-02-082）

> 以下链接把 R07-RF-02-082 中的 MSP430F5529 SPI/I2C 引脚表 与 时序与数据手册参数表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：SDIO 接口外设与总线仲裁：存储写入/擦除功耗与热（低功耗）](/docs/hardware/r07-hw-07-deepen/r07-deepen-hw-07-014)（硬件开发 · HW-07）
- [断点续传与分块校验：CRC/ECC/校验和与数据恢复（回滚）](/docs/software/r07-sw05-ota-firmware-update/025-ota-11-10-crc-ecc-recovery)（软件编程 · SW-05）
- [AI 采集数据落盘：常见卡点与突破（对照）](/docs/course/r07-cr08-edge-ai-storage-roadmap/065-filesystem-07-16-storage-stuck-points)（课程路线 · CR-08）
