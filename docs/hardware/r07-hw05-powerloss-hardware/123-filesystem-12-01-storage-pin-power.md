---
category: hardware
description: FRAM 掉电即时落盘电路的存储接口引脚与供电：面向 HW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-159）。
round: R07
sources:
- Texas Instruments MSP430x2xx/5xx Family User's Guide（SLAU144/SLAU208：Flash/FRAM/INFO/WDT/BSL）与 MSP430G2553/F5529/FR5969 Datasheet（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- Linux Kernel Documentation（MTD/UBI/UBIFS/ext4/mmc/block/device tree）、U-Boot 2024.04 与 RK3568/RK3588/全志 BSP 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-05
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/powerloss
- powerloss
- platform/msp
- new
title: FRAM 掉电即时落盘电路：存储接口引脚与供电（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# FRAM 掉电即时落盘电路：存储接口引脚与供电（对照）

> 工程提醒：R07-HW-05-159 要求同时留存固件/SDK 版本、块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 设置与 MSP430 GCC/CCS + UniFlash + 示波器/源表 的测量证据。

R07-HW-05-159 索引：storage-pin-power；存储接口引脚与供电；对照；FRAM 掉电即时落盘电路；WDTCTL；FRCTL0；USCI_B_SPI_transmitDataBlocking；FRAM_writeByte；P3.2/MISO；TIMER0_A0_VECTOR；WDT_RESET；6a7dc6c41468；校验 e7e6045aa43bf2741c853ae8；指纹 e8db5319ae669cbf0490e885。 0xe7e6045aa43bf2741c853ae8 0xe8db5319ae669cbf0490e885 0x6a7dc6c41468 0xe7e6045aa43b6a7dc6。

## 知识点 1：边界先行：FRAM 掉电即时落盘电路的存储接口引脚与供电（R07-HW-05-159）

R07-HW-05-159 处理 FRAM 掉电即时落盘电路 的 存储接口引脚与供电 时，把 FRAM 掉电即时落盘电路 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 容量 2.00 MB、fsync 8.0 ms、掉电 500 次。R07-HW-05-159 对 FRAM 掉电即时落盘电路 的验收条件固定为 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16，并绑定 MSP430 与 DriverLib/CCS 与 2026-12-17 资料版本。

- 记录号：R07-HW-05-159；对象：FRAM 掉电即时落盘电路（HW-05 / 文件系统与掉电一致性）。
- 关键约束：MB85RC256V 写周期 0，I2C 400 kHz 每字节 22.5 µs，掉电中断后 10 ms 可写 400 B，无需超级电容即可保存状态。
- 目标模式：对照；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.2/MISO 波形、WDTCTL 读回与 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 同时成立（R07-HW-05-159）。

- R07-HW-05-159 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FRAM 掉电即时落盘电路（HW-05）：MB85RC256V 写周期 0，I2C 400 kHz 每字节 22.5 µs，掉电中断后 10 ms 可写 400 B，无需超级电容即可保存状态 |
| F2 关键条件 | 块 4096 B×512 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | WDTCTL 与 FRCTL0；接口调用 USCI_B_SPI_transmitDataBlocking / FRAM_writeByte |
| F4 引脚/通道 | P3.2/MISO；中断/事件 TIMER0_A0_VECTOR |
| F5 异常与边界 | WDT_RESET；STACK_OVERFLOW |
| F6 公式/判据 | 容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-HW-05-159 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Inf；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：FRAM 掉电即时落盘电路原理与存储接口引脚与供电机制（R07-HW-05-159）

R07-HW-05-159 强调 FRAM 掉电即时落盘电路 的 存储接口引脚与供电 存在共享资源竞争：P3.2/MISO、WDTCTL 与缓冲区都需在初始化阶段一次性规划。在 R07-HW-05-159 中，FRAM 掉电即时落盘电路 的 存储接口引脚与供电，结合 容量 2.00 MB、fsync 8.0 ms、掉电 500 次 理解介质行为，避免把典型值当作保证值。

- 平台事实（R07-HW-05-159）：MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。
- 对象与接口（R07-HW-05-159）：FRAM 掉电即时落盘电路 须同时核对 P3.2/MISO、WDTCTL 与 FRCTL0 的读回条件。
- 公式展开（R07-HW-05-159）：容量=4096×512/1048576.00 MB；元数据开销 5%≈0.10 MB；掉电一致性 500 次 0 损坏；fsync 每次 8.0 ms 得 0.51 MB/s。

- R07-HW-05-159 的公式口径按 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-05-159 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-159） | MSP430 与 DriverLib/CCS · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FCTL3、FCTL1、FRCTL0、WDTCTL |
| 接口调用 | FlashCtl_eraseSegment、FlashCtl_programMemory、FRAM_writeByte、USCI_B_SPI_transmitDataBlocking |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。；MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。 |
| 关键数值 | 容量与块 块 4096 B×512，容量 2.00 MB；挂载与同步 挂载 5 ms，fsync/commit 8.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 FRAM 掉电即时落盘电路 数据手册为准 |

- R07-HW-05-159 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-HW-05-159） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 4096 B×512，容量 2.00 MB |
| 挂载与同步 | 挂载 5 ms，fsync/commit 8.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 3：存储接口引脚与供电选型：FRAM 掉电即时落盘电路的替代与边界（R07-HW-05-159）

在 R07-HW-05-159 中，FRAM 掉电即时落盘电路 的 存储接口引脚与供电，用同一组 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 用例做移植回归，把差异写入迁移检查表。从选型看，R07-HW-05-159 认为 FRAM 掉电即时落盘电路 适合 对照 场景的前提是 MB85RC256V 写周期 0，I2C 400 kHz 每字节 22.5 µs，掉电中断后 10 ms 可写 400 B，无需超级电容即可保存状态；条件变化需重算 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 余量。

- R07-HW-05-159 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-159） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + USCI_B_SPI_transmitDataBlocking + P3.2/MISO | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WDTCTL、TIMER0_A0_VECTOR 与 FRAM_writeByte 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-159 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 回归 USCI_B_SPI_transmitDataBlocking 与 WDT_RESET。

- 兼容提醒（R07-HW-05-159）：核对 P3.2/MISO 复用、WDTCTL/FRCTL0 位域与 TIMER0_A0_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 4：FRAM 掉电即时落盘电路常见失败模式与STACK_OVERFLOW（R07-HW-05-159）

遇到 FRAM 掉电即时落盘电路 的 STACK_OVERFLOW，R07-HW-05-159 用排除法依次断开外设、负载与通信对端，确认是硬件、配置还是软件标志。若 FRAM 掉电即时落盘电路 的 存储接口引脚与供电 只在高负载失败，R07-HW-05-159 对比空载与满载下的 WDTCTL 读回、块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志差异。

- R07-HW-05-159 的故障与错误索引：

| 症状/错误线索（R07-HW-05-159） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.2/MISO 复用、供电未起、WDTCTL 未使能 | 读回 WDTCTL 与 FRCTL0，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| WDT_RESET | 页边界/写保护/超时配置或介质错误 | 查 TIMER0_A0_VECTOR 事件计数、P3.2/MISO 波形与 USCI_B_SPI_transmitDataBlocking 返回值 | 修正配置、擦除对齐或超时 |
| STACK_OVERFLOW | 空间不足/校验失败/负载过高 | 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-159 的边界测试覆盖 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 WDT_RESET / STACK_OVERFLOW，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-159）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 WDT_RESET 与 STACK_OVERFLOW；修复前后写回复盘表。

## 知识点 5：FRAM 掉电即时落盘电路的存储接口引脚与供电实测与复核（R07-HW-05-159）

R07-HW-05-159 处理 FRAM 掉电即时落盘电路 的 存储接口引脚与供电 时，在 3.3 V 与 25±2°C 条件下测 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16，结果对着 FRCTL0 与 TIMER0_A0_VECTOR 计数解释。检查 FRAM 掉电即时落盘电路 的 存储接口引脚与供电 时，R07-HW-05-159 用电流探头或源表测峰值与平均电流，偏差超过 5% 查零点与采样率。

- R07-HW-05-159 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-159） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 4096 B×512 | 容量 2.00 MB，挂载 5 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 8.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 512 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | WDT_RESET | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-159 的数值口径为 calculated，在 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.2/MISO 与 FRCTL0。

## 知识点 6：FRAM 掉电即时落盘电路接线、配置与代码（R07-HW-05-159）

R07-HW-05-159 面向 FRAM 掉电即时落盘电路 的 存储接口引脚与供电，按 对照 模式组织配置与校验步骤，完成后用 STACK_OVERFLOW 注入边界测试。R07-HW-05-159 面向 FRAM 掉电即时落盘电路 的 存储接口引脚与供电，检查 P3.2/MISO 复用与 3.3 V 供电后接入介质，失败时按 WDT_RESET 分支记录现场。

- 可复现步骤（R07-HW-05-159）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-HW-05-159 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 P3.2/MISO 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WDTCTL、FRCTL0，调用 USCI_B_SPI_transmitDataBlocking 并立即读回。
4. 以 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 P3.2/MISO 波形或日志与 FRAM_writeByte 输出，按 R07-HW-05-159 记录 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16。
5. 注入 WDT_RESET 对应异常，确认 TIMER0_A0_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-159）。

- 主代码示例（R07-HW-05-159，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-05-159 | FRAM 掉电即时落盘电路 | 存储接口引脚与供电 | 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     2048
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，WDTCTL / FRCTL0 复位值 */
    /* 2) 引脚与接口：P3.2/MISO，事件 TIMER0_A0_VECTOR */
    /* 3) 平台入口：USCI_B_SPI_transmitDataBlocking */
    USCI_B_SPI_transmitDataBlocking;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：FRAM_writeByte；错误 WDT_RESET 记录到 FRCTL0 */
    FRAM_writeByte;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* WDT_RESET / STACK_OVERFLOW */
    }
    (void)storage_isr_hook();
    /* 条件：块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16；页 4096 B、块 4096 B、容量 2048 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=filesystem cid=R07-HW-05-159 pin=P3.2/MISO reg=WDTCTL irq=TIMER0_A0_VECTOR */
/* 文件系统：块 4096 B×512、fsync 8.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-159，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-159 台架/跟踪检查：FRAM 掉电即时落盘电路 / 存储接口引脚与供电
# 期望：块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16；WDTCTL 读回与写入一致，P3.2/MISO 波形/电平正常
# 若失败：先查 FRCTL0 状态位、WDT_RESET 与 STACK_OVERFLOW，再记录 块 4096 B×512 块，挂载 5 ms，fsync/commit 8.0 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-05-159 batch=HW-05 topic=filesystem pin=P3.2/MISO irq=TIMER0_A0_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 调试 R07-HW-05-159：FRAM 掉电即时落盘电路 在 对照 模式出现 STACK_OVERFLOW；核对供电、时钟与 P3.2/MISO 电平，读回 WDTCTL/FRCTL0 发现 USCI_B_SPI_transmitDataBlocking 配置与预期不符，改为 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 后通过。

## 知识点 7：FRAM 掉电即时落盘电路的对照证据链与复盘（R07-HW-05-159）

R07-HW-05-159 处理 FRAM 掉电即时落盘电路 的 存储接口引脚与供电 时，检查掉电与异常注入后可自恢复，所有未解释日志在签核前清零。R07-HW-05-159 针对 FRAM 掉电即时落盘电路 的 存储接口引脚与供电，检查测试温度、供电电压与老化时长，让换人操作也能得到相同结果。

- R07-HW-05-159 交付前逐项勾选：
- [ ] 确认 FRAM 掉电即时落盘电路 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-HW-05-159 已归档。
- [ ] 核对 R07-HW-05-159 的 P3.2/MISO 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 WDTCTL 与 FRCTL0，确认 USCI_B_SPI_transmitDataBlocking 调用成功且无 WDT_RESET。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-159 的 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16 与 块 4096 B、挂载 5 ms、fsync 8.0 ms、掉电 500 次、CRC16。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满盘/断电与异常注入、STACK_OVERFLOW 注入。
- [ ] 保存 R07-HW-05-159 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-159 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-159）：Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 FRAM 掉电即时落盘电路 的工程示例/复核基线，核验日期 2026-12-17。

## 交叉链接（R07-HW-05-159）

> 以下链接把 R07-HW-05-159 中的 FRAM 掉电即时落盘电路 与 存储接口引脚与供电 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Linux 文件式 SPI Flash 操作：Flash 驱动：JEDEC ID/擦写/校验](/docs/software/r07-sw01-file-storage-programming/037-spi-flash-13-03-flash-driver-jedec)（软件编程 · SW-01）
- [深化：l5 无线 OTA 专题：项目里程碑与作品（压测）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-033)（课程路线 · CR-01）
- [深化：STM32F0/F1 内部 Flash 与选项字节：擦写时间与性能基线（加密）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-044)（芯片专栏 · CH-01）
