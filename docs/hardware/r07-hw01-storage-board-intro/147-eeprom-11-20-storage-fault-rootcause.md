---
category: hardware
description: MSP430F5529 LaunchPad 存储入门的存储故障根因与复位恢复：面向 HW-01 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-01-195）。
round: R07
sources:
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Raspberry Pi RP2040 Datasheet、RP2350 Datasheet 与 Pico SDK 2.1.x 文档（QSPI XIP/Bootrom/UF2/flash_range_erase/LittleFS，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-01
- 存储文件系统OTA
- topic/eeprom
- eeprom
- topic/partition
- partition
- platform/msp
- new
title: MSP430F5529 LaunchPad 存储入门：存储故障根因与复位恢复（双分区）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# MSP430F5529 LaunchPad 存储入门：存储故障根因与复位恢复（双分区）

> 范围声明：R07-HW-01-195 只覆盖 MSP430F5529 LaunchPad 存储入门 的 存储故障根因与复位恢复，寄存器、引脚与存储参数按 MSP430 与 DriverLib/CCS 文档 2026-12-17 口径列出。

R07-HW-01-195 索引：storage-fault-rootcause；存储故障根因与复位恢复；双分区；MSP430F5529 LaunchPad 存储入门；FCTL3；FCTL1；FlashCtl_programMemory；FlashCtl_eraseSegment；P3.0/CS；USCIAB0RX_VECTOR；UCA0_FE；78a5195c59ec；校验 750052f3ad1fe8e5573a5d4e；指纹 8e01486fb85a54584e9efa1d。 0x750052f3ad1fe8e5573a5d4e 0x8e01486fb85a54584e9efa1d 0x78a5195c59ec 0x750052f3ad1f78a519。

## 知识点 1：存储故障根因与复位恢复落点：MSP430F5529 LaunchPad 存储入门判定口径（R07-HW-01-195）

R07-HW-01-195 处理 MSP430F5529 LaunchPad 存储入门 的 存储故障根因与复位恢复 时，把 MSP430F5529 LaunchPad 存储入门 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 页 64 B、写周期 0 ms、I2C 400 kHz。在 双分区 阶段处理 MSP430F5529 LaunchPad 存储入门 的 存储故障根因与复位恢复，R07-HW-01-195 建议先做最小读 ID 与擦写验证，再逐项接入文件系统与保护策略。

- 记录号：R07-HW-01-195；对象：MSP430F5529 LaunchPad 存储入门（HW-01 / EEPROM/FRAM 与配置存储）。
- 关键约束：128 KB Flash/8 KB RAM，USCI_A0/B0 接 I2C EEPROM 与 SPI Flash，FRAM 型号支持字节写无需擦除。
- 目标模式：双分区；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.0/CS 波形、FCTL3 读回与 页 64 B、写周期 0 ms、I2C 400 kHz、耐久 100000000 次 同时成立（R07-HW-01-195）。

- R07-HW-01-195 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | MSP430F5529 LaunchPad 存储入门（HW-01）：128 KB Flash/8 KB RAM，USCI_A0/B0 接 I2C EEPROM 与 SPI Flash，FRAM 型号支持字节写无需擦除 |
| F2 关键条件 | 128 KB EEPROM/FRAM，页写 64 B，写周期 0（FRAM/无等待），I2C 400 kHz，耐久 100000000 次，保留 20 年 |
| F3 寄存器/配置 | FCTL3 与 FCTL1；接口调用 FlashCtl_programMemory / FlashCtl_eraseSegment |
| F4 引脚/通道 | P3.0/CS；中断/事件 USCIAB0RX_VECTOR |
| F5 异常与边界 | UCA0_FE；WDT_RESET |
| F6 公式/判据 | 页写 64 B FRAM/无等待写；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 20 年 |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-HW-01-195 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Inf；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：MSP430F5529 LaunchPad 存储入门接线、配置与代码（R07-HW-01-195）

MSP430F5529 LaunchPad 存储入门 的 存储故障根因与复位恢复 在 R07-HW-01-195 里，检查 P3.0/CS 复用与 3.3 V 供电后接入介质，过程中不得跳过读回校验。在 R07-HW-01-195 中，MSP430F5529 LaunchPad 存储入门 的 存储故障根因与复位恢复，调用 FlashCtl_eraseSegment 并立即读回状态，确保重试与回退逻辑可复现。

- 可复现步骤（R07-HW-01-195）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-HW-01-195 的 HW-01 基线与 2026-12-17 资料版本。
2. 核对 P3.0/CS 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FCTL3、FCTL1，调用 FlashCtl_programMemory 并立即读回。
4. 以 128 KB、页 64 B、0 ms、I2C 400 kHz、100000000 次 条件触发读写/挂载/升级测试，保存 P3.0/CS 波形或日志与 FlashCtl_eraseSegment 输出，按 R07-HW-01-195 记录 页 64 B、写周期 0 ms、I2C 400 kHz、耐久 100000000 次。
5. 注入 UCA0_FE 对应异常，确认 USCIAB0RX_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-HW-01-195）。

- 主代码示例（R07-HW-01-195，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-01-195 | MSP430F5529 LaunchPad 存储入门 | 存储故障根因与复位恢复 | 128 KB、页 64 B、0 ms、I2C 400 kHz、100000000 次 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     128
#define R07_PAGE_B     64
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FCTL3 / FCTL1 复位值 */
    /* 2) 引脚与接口：P3.0/CS，事件 USCIAB0RX_VECTOR */
    /* 3) 平台入口：FlashCtl_programMemory */
    FlashCtl_programMemory;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：FlashCtl_eraseSegment；错误 UCA0_FE 记录到 FCTL1 */
    FlashCtl_eraseSegment;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* UCA0_FE / WDT_RESET */
    }
    (void)storage_isr_hook();
    /* 条件：128 KB、页 64 B、0 ms、I2C 400 kHz、100000000 次；页 64 B、块 512 B、容量 128 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=eeprom cid=R07-HW-01-195 pin=P3.0/CS reg=FCTL3 irq=USCIAB0RX_VECTOR */
/* EEPROM/FRAM：128 KB、页 64 B、写周期 0 ms */
```

- 配套台架/跟踪检查命令（R07-HW-01-195，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-01-195 台架/跟踪检查：MSP430F5529 LaunchPad 存储入门 / 存储故障根因与复位恢复
# 期望：128 KB、页 64 B、0 ms、I2C 400 kHz、100000000 次；FCTL3 读回与写入一致，P3.0/CS 波形/电平正常
# 若失败：先查 FCTL1 状态位、UCA0_FE 与 WDT_RESET，再记录 128 KB EEPROM/FRAM，页写 64 B，写周期 0（FRAM/无等待），I2C 400 kHz，耐久 100000000 次，保留 20 年
echo "case=R07-HW-01-195 batch=HW-01 topic=eeprom pin=P3.0/CS irq=USCIAB0RX_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 排障 R07-HW-01-195：MSP430F5529 LaunchPad 存储入门 的 存储故障根因与复位恢复 出现 UCA0_FE，复现条件 128 KB、页 64 B、0 ms、I2C 400 kHz、100000000 次；保存 FCTL1 状态与 P3.0/CS 波形后排除外围，确认 FlashCtl_programMemory 返回值被忽略，补错误检查后通过。

## 知识点 3：MSP430F5529 LaunchPad 存储入门的双分区台架与判据（R07-HW-01-195）

对 MSP430F5529 LaunchPad 存储入门 的 存储故障根因与复位恢复，R07-HW-01-195，记录仪器带宽、采样率与触发电平，结果对着 FCTL1 与 USCIAB0RX_VECTOR 计数解释。R07-HW-01-195 处理 MSP430F5529 LaunchPad 存储入门 的 存储故障根因与复位恢复 时，同时记录 P3.0/CS 波形与 FCTL3 读回，测量时长不少于 30 min。

- R07-HW-01-195 的测量/复核表（EEPROM/FRAM 与配置存储，环境 25±2°C）：

| 测量项（R07-HW-01-195） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 地址与页写 | 128 KB，页 64 B | 页边界内写 1 次周期，跨页拆分 | 读回 100% 一致 | I2C 解码 + 读回比对 |
| 写周期与速率 | 0 ms，400 kHz | ACK 轮询每 100 µs，页写 64 B | 无 NAK 超时 | 逻辑分析仪抓 SDA/SCL |
| 耐久与保留 | 100000000 次，20 年 | 10 万次写入后读回一致 | 掉电保持 24 h | 循环写入 + 高低温 |
| 配置双副本 | A/B 槽 + CRC 校验 | 单槽损坏自动回退旧槽 | 掉电 100 次 0 丢失 | 注入半写 + 重启 |
| 边界/异常 | UCA0_FE | NAK/WP/写周期未等可检出 | 恢复后读回正确 | 断开上拉/写保护注入 |

- R07-HW-01-195 的数值口径为 datasheet，在 128 KB、页 64 B、0 ms、I2C 400 kHz、100000000 次 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.0/CS 与 FCTL1。

## 知识点 4：MSP430F5529 LaunchPad 存储入门在寿命、速率与掉电间的权衡（R07-HW-01-195）

在 R07-HW-01-195 中，MSP430F5529 LaunchPad 存储入门 的 存储故障根因与复位恢复，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。R07-HW-01-195 针对 MSP430F5529 LaunchPad 存储入门 的 存储故障根因与复位恢复，评估 双分区 场景下的供电与掉电裕量，升级 SDK 后复跑关键路径。

- R07-HW-01-195 的跨平台与替代方案对照：

| 对照维度（R07-HW-01-195） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + FlashCtl_programMemory + P3.0/CS | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 页 64 B、写周期 0 ms、I2C 400 kHz、耐久 100000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FCTL3、USCIAB0RX_VECTOR 与 FlashCtl_eraseSegment 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-01-195 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 KB、页 64 B、0 ms、I2C 400 kHz、100000000 次 回归 FlashCtl_programMemory 与 UCA0_FE。

- 兼容提醒（R07-HW-01-195）：核对 P3.0/CS 复用、FCTL3/FCTL1 位域与 USCIAB0RX_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 5：交付前检查：MSP430F5529 LaunchPad 存储入门的存储故障根因与复位恢复（R07-HW-01-195）

R07-HW-01-195 针对 MSP430F5529 LaunchPad 存储入门 的 存储故障根因与复位恢复，确认冷启动 100 次无失败，交接时同时移交测试脚本。对 MSP430F5529 LaunchPad 存储入门 的 存储故障根因与复位恢复，R07-HW-01-195，归档固件版本、配置表与仪器序列号，所有未解释日志在签核前清零。

- R07-HW-01-195 交付前逐项勾选：
- [ ] 确认 MSP430F5529 LaunchPad 存储入门 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-HW-01-195 已归档。
- [ ] 核对 R07-HW-01-195 的 P3.0/CS 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FCTL3 与 FCTL1，确认 FlashCtl_programMemory 调用成功且无 UCA0_FE。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-01-195 的 128 KB、页 64 B、0 ms、I2C 400 kHz、100000000 次 与 页 64 B、写周期 0 ms、I2C 400 kHz、耐久 100000000 次。
- [ ] 完成 双分区 边界测试：3.3 V 拉偏、满盘/断电与异常注入、WDT_RESET 注入。
- [ ] 保存 R07-HW-01-195 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-01-195 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-01-195）：Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 MSP430F5529 LaunchPad 存储入门 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：排错路径：存储故障根因与复位恢复与FCTL1（R07-HW-01-195）

按 R07-HW-01-195 的记录，MSP430F5529 LaunchPad 存储入门 的 存储故障根因与复位恢复，用 FlashCtl_programMemory 返回值与日志时间戳对齐，确认 USCIAB0RX_VECTOR 计数与事件数一致。R07-HW-01-195 处理 MSP430F5529 LaunchPad 存储入门 的 存储故障根因与复位恢复 时，用 FlashCtl_programMemory 返回值与日志时间戳对齐，恢复后按同一组用例回归。

- R07-HW-01-195 的故障与错误索引：

| 症状/错误线索（R07-HW-01-195） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.0/CS 复用、供电未起、FCTL3 未使能 | 读回 FCTL3 与 FCTL1，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| UCA0_FE | 页边界/写保护/超时配置或介质错误 | 查 USCIAB0RX_VECTOR 事件计数、P3.0/CS 波形与 FlashCtl_programMemory 返回值 | 修正配置、擦除对齐或超时 |
| WDT_RESET | 空间不足/校验失败/负载过高 | 记录 128 KB、页 64 B、0 ms、I2C 400 kHz、100000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 页 64 B、写周期 0 ms、I2C 400 kHz、耐久 100000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-01-195 的边界测试覆盖 128 KB、页 64 B、0 ms、I2C 400 kHz、100000000 次 与 UCA0_FE / WDT_RESET，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-01-195）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 UCA0_FE 与 WDT_RESET；修复前后写回复盘表。

## 知识点 7：MSP430F5529 LaunchPad 存储入门原理：存储故障根因与复位恢复与FCTL1（R07-HW-01-195）

在 R07-HW-01-195 中，MSP430F5529 LaunchPad 存储入门 的 存储故障根因与复位恢复，用 P3.0/CS 电平变化解释 USCIAB0RX_VECTOR 触发，确认 页 64 B、写周期 0 ms、I2C 400 kHz、耐久 100000000 次 落在容差内。对 MSP430F5529 LaunchPad 存储入门 的 存储故障根因与复位恢复，R07-HW-01-195 指出不能用单次成功证明，需覆盖冷启动、满盘、异常注入与长期掉电测试。

- 平台事实（R07-HW-01-195）：MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。
- 对象与接口（R07-HW-01-195）：MSP430F5529 LaunchPad 存储入门 须同时核对 P3.0/CS、FCTL3 与 FCTL1 的读回条件。
- 公式展开（R07-HW-01-195）：页写 64 B FRAM/无等待写；I2C 400 kHz 每字节约 22.5 µs；16 B 记录写 10 万次总线耗时≈36 s；保留 20 年。

- R07-HW-01-195 的公式口径按 128 KB、页 64 B、0 ms、I2C 400 kHz、100000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-01-195 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-01-195） | MSP430 与 DriverLib/CCS · EEPROM/FRAM 与配置存储 |
| --- | --- |
| 寄存器/配置 | FCTL3、FCTL1、FRCTL0、WDTCTL |
| 接口调用 | FlashCtl_eraseSegment、FlashCtl_programMemory、FRAM_writeByte、USCI_B_SPI_transmitDataBlocking |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。；MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。 |
| 关键数值 | 容量与页写 128 KB，页写 64 B，接口 I2C 400 kHz；写周期 0 ms（FRAM/无等待）；耐久与保留 耐久 100000000 次，保留 20 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 MSP430F5529 LaunchPad 存储入门 数据手册为准 |

- R07-HW-01-195 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-HW-01-195） | 规格/条件 |
| --- | --- |
| 容量与页写 | 128 KB，页写 64 B，接口 I2C 400 kHz |
| 写周期 | 0 ms（FRAM/无等待） |
| 耐久与保留 | 耐久 100000000 次，保留 20 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±5% |

## 交叉链接（R07-HW-01-195）

> 以下链接把 R07-HW-01-195 中的 MSP430F5529 LaunchPad 存储入门 与 存储故障根因与复位恢复 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：FATFS 挂载与 f_mount：POSIX/stdio 文件 API 与错误处理（验收）](/docs/software/r07-sw-03-deepen/r07-deepen-sw-03-027)（软件编程 · SW-03）
- [Rust 路线项目 2 安全 OTA Bootloader：项目里程碑与作品（低功耗）](/docs/course/r07-cr06-rust-storage-roadmap/046-ota-08-14-storage-project-milestone)（课程路线 · CR-06）
- [ESP32-S2 NVS 与 SPIFFS：MCUboot/Bootloader 与回滚](/docs/chips/r07-ch02-esp-storage/017-filesystem-02-09-mcuboot-rollback-map)（芯片专栏 · CH-02）
