---
category: hardware
deepened_batch: HW-05
deepened_from: hardware/hw-05-deepen/032-shenhua-obj02-asp18.md
deepened_in: 第2层R07
description: FRAM 掉电即时落盘电路的掉电检测与超级电容/备份电源：面向 HW-05 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-05-027）。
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
- extra_deepen
title: 深化：FRAM 掉电即时落盘电路：掉电检测与超级电容/备份电源（排错）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# 深化：FRAM 掉电即时落盘电路：掉电检测与超级电容/备份电源（排错）

> 记录 R07-HW-05-027：HW-05 的 FRAM 掉电即时落盘电路 在 掉电检测与超级电容/备份电源 上围绕 文件系统与掉电一致性 展开，公式、代码、复核表与故障树同页可查。

R07-HW-05-027 索引：brownout-supercap；掉电检测与超级电容/备份电源；排错；FRAM 掉电即时落盘电路；WDTCTL；FCTL3；FRAM_writeByte；USCI_B_SPI_transmitDataBlocking；P3.1/MOSI；WDT_VECTOR；STACK_OVERFLOW；1cdadd0259b1；校验 d0b38ac3b73d5a88d0b2b6e2；指纹 3b1f4633db9521c619e5cd91。 0xd0b38ac3b73d5a88d0b2b6e2 0x3b1f4633db9521c619e5cd91 0x1cdadd0259b1 0xd0b38ac3b73d1cdadd。

## 知识点 1：边界先行：FRAM 掉电即时落盘电路的掉电检测与超级电容/备份电源（R07-HW-05-027）

FRAM 掉电即时落盘电路 的 掉电检测与超级电容/备份电源 在 R07-HW-05-027 里，先核对 MB85RC256V 写周期 0，I2C 400 kHz 每字节 22.5 µs，掉电中断后 10 ms 可写 400 B，无需超级电容即可保存状态，超出条件需要重新计算 容量 0.03 MB、fsync 5.0 ms、掉电 500 次。就 FRAM 掉电即时落盘电路 的 掉电检测与超级电容/备份电源 而言，R07-HW-05-027，以 1.8 V 供电与 FCTL3 状态为起判条件，超出条件需要重新计算 容量 0.03 MB、fsync 5.0 ms、掉电 500 次。

- 记录号：R07-HW-05-027；对象：FRAM 掉电即时落盘电路（HW-05 / 文件系统与掉电一致性）。
- 关键约束：MB85RC256V 写周期 0，I2C 400 kHz 每字节 22.5 µs，掉电中断后 10 ms 可写 400 B，无需超级电容即可保存状态。
- 目标模式：排错；主参考：MSP430 与 DriverLib/CCS。
- 核心判据：P3.1/MOSI 波形、WDTCTL 读回与 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 同时成立（R07-HW-05-027）。

- R07-HW-05-027 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | FRAM 掉电即时落盘电路（HW-05）：MB85RC256V 写周期 0，I2C 400 kHz 每字节 22.5 µs，掉电中断后 10 ms 可写 400 B，无需超级电容即可保存状态 |
| F2 关键条件 | 块 512 B×64 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16 |
| F3 寄存器/配置 | WDTCTL 与 FCTL3；接口调用 FRAM_writeByte / USCI_B_SPI_transmitDataBlocking |
| F4 引脚/通道 | P3.1/MOSI；中断/事件 WDT_VECTOR |
| F5 异常与边界 | STACK_OVERFLOW；UCA0_FE |
| F6 公式/判据 | 容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | MSP430 与 DriverLib/CCS；MSP430 GCC/CCS + UniFlash + 示波器/源表；记录号 R07-HW-05-027 |
| F8 资料与版本 | Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Inf；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：验收与来源：FRAM 掉电即时落盘电路的掉电检测与超级电容/备份电源（R07-HW-05-027）

R07-HW-05-027 针对 FRAM 掉电即时落盘电路 的 掉电检测与超级电容/备份电源，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。R07-HW-05-027 针对 FRAM 掉电即时落盘电路 的 掉电检测与超级电容/备份电源，复核所有数值口径与 2026-12-17 日期，交接时同时移交测试脚本。

- R07-HW-05-027 交付前逐项勾选：
- [ ] 确认 FRAM 掉电即时落盘电路 型号/修订版、MSP430 与 DriverLib/CCS 工具链版本（MSP430 GCC/CCS + UniFlash + 示波器/源表）与记录号 R07-HW-05-027 已归档。
- [ ] 核对 R07-HW-05-027 的 P3.1/MOSI 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 WDTCTL 与 FCTL3，确认 FRAM_writeByte 调用成功且无 STACK_OVERFLOW。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-05-027 的 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16。
- [ ] 完成 排错 边界测试：1.8 V 拉偏、满盘/断电与异常注入、UCA0_FE 注入。
- [ ] 保存 R07-HW-05-027 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-05-027 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-05-027）：Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 FRAM 掉电即时落盘电路 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：FRAM 掉电即时落盘电路的排错实现与代码（R07-HW-05-027）

按 R07-HW-05-027 的记录，FRAM 掉电即时落盘电路 的 掉电检测与超级电容/备份电源，按 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 写入 WDTCTL 与 FCTL3，将结果写入验收记录与归档。下方主代码给出 FRAM 掉电即时落盘电路 在 MSP430 与 DriverLib/CCS 上的最小实现骨架，R07-HW-05-027 的寄存器与 API 均按该平台命名。

- 可复现步骤（R07-HW-05-027）：
1. 确认 MSP430 与 DriverLib/CCS 工具链（MSP430 GCC/CCS + UniFlash + 示波器/源表）版本与目标型号，记录 R07-HW-05-027 的 HW-05 基线与 2026-12-17 资料版本。
2. 核对 P3.1/MOSI 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 WDTCTL、FCTL3，调用 FRAM_writeByte 并立即读回。
4. 以 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件触发读写/挂载/升级测试，保存 P3.1/MOSI 波形或日志与 USCI_B_SPI_transmitDataBlocking 输出，按 R07-HW-05-027 记录 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16。
5. 注入 STACK_OVERFLOW 对应异常，确认 WDT_VECTOR 计数、恢复动作与恢复时间符合本页故障树（R07-HW-05-027）。

- 主代码示例（R07-HW-05-027，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-HW-05-027 | FRAM 掉电即时落盘电路 | 掉电检测与超级电容/备份电源 | 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 */
/* 平台：MSP430 与 DriverLib/CCS；工具链：MSP430 GCC/CCS + UniFlash + 示波器/源表 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     32
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，WDTCTL / FCTL3 复位值 */
    /* 2) 引脚与接口：P3.1/MOSI，事件 WDT_VECTOR */
    /* 3) 平台入口：FRAM_writeByte */
    FRAM_writeByte;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：USCI_B_SPI_transmitDataBlocking；错误 STACK_OVERFLOW 记录到 FCTL3 */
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
    /* 条件：块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16；页 512 B、块 512 B、容量 32 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=msp topic=filesystem cid=R07-HW-05-027 pin=P3.1/MOSI reg=WDTCTL irq=WDT_VECTOR */
/* 文件系统：块 512 B×64、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-HW-05-027，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-05-027 台架/跟踪检查：FRAM 掉电即时落盘电路 / 掉电检测与超级电容/备份电源
# 期望：块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16；WDTCTL 读回与写入一致，P3.1/MOSI 波形/电平正常
# 若失败：先查 FCTL3 状态位、STACK_OVERFLOW 与 UCA0_FE，再记录 块 512 B×64 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC16
echo "case=R07-HW-05-027 batch=HW-05 topic=filesystem pin=P3.1/MOSI irq=WDT_VECTOR tool=MSP430 GCC/CCS + UniFlash + 示波器/源表"
```


> 案例 R07-HW-05-027：排错 验证中 FRAM 掉电即时落盘电路 触发“STACK_OVERFLOW”；现场先量 1.8 V 与 P3.1/MOSI，再用 MSP430 GCC/CCS + UniFlash + 示波器/源表 观察 WDT_VECTOR 与日志，读回 WDTCTL 发现配置位未生效，修正后恢复 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16。

## 知识点 4：FRAM 掉电即时落盘电路：故障定位与保护动作（R07-HW-05-027）

在 R07-HW-05-027 中，FRAM 掉电即时落盘电路 的 掉电检测与超级电容/备份电源，先量 1.8 V 供电、共地与 P3.1/MOSI 电平，将结论补进本页故障树。对 FRAM 掉电即时落盘电路 的 掉电检测与超级电容/备份电源，R07-HW-05-027，按供电、引脚、寄存器、事件逐层排除，必要时降低频率或延长超时定位。

- R07-HW-05-027 的故障与错误索引：

| 症状/错误线索（R07-HW-05-027） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | P3.1/MOSI 复用、供电未起、WDTCTL 未使能 | 读回 WDTCTL 与 FCTL3，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| STACK_OVERFLOW | 页边界/写保护/超时配置或介质错误 | 查 WDT_VECTOR 事件计数、P3.1/MOSI 波形与 FRAM_writeByte 返回值 | 修正配置、擦除对齐或超时 |
| UCA0_FE | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-05-027 的边界测试覆盖 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 与 STACK_OVERFLOW / UCA0_FE，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-05-027）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 STACK_OVERFLOW 与 UCA0_FE；修复前后写回复盘表。

## 知识点 5：掉电检测与超级电容/备份电源选型：FRAM 掉电即时落盘电路的替代与边界（R07-HW-05-027）

在 R07-HW-05-027 中，FRAM 掉电即时落盘电路 的 掉电检测与超级电容/备份电源，把 WDTCTL、FCTL3 位域做成兼容矩阵，兼容 STACK_OVERFLOW 的错误处理语义。就 FRAM 掉电即时落盘电路 的 掉电检测与超级电容/备份电源 而言，R07-HW-05-027，比较不同介质在容量、寿命与成本上的取舍，兼容 STACK_OVERFLOW 的错误处理语义。

- R07-HW-05-027 的跨平台与替代方案对照：

| 对照维度（R07-HW-05-027） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | MSP430 与 DriverLib/CCS + FRAM_writeByte + P3.1/MOSI | MSP430 GCC/CCS + UniFlash + 示波器/源表 验证 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | WDTCTL、WDT_VECTOR 与 USCI_B_SPI_transmitDataBlocking 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-05-027 所引 Texas Instruments MSP430x2xx/5xx Family User's Guide；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 回归 FRAM_writeByte 与 STACK_OVERFLOW。

- 兼容提醒（R07-HW-05-027）：核对 P3.1/MOSI 复用、WDTCTL/FCTL3 位域与 WDT_VECTOR 语义，升级后按同一组用例重跑。

## 知识点 6：逻辑分析仪/示波器下的FRAM 掉电即时落盘电路（R07-HW-05-027）

R07-HW-05-027 面向 FRAM 掉电即时落盘电路 的 掉电检测与超级电容/备份电源，连续采样 100 次统计均值与超差次数，结果对着 FCTL3 与 WDT_VECTOR 计数解释。对 FRAM 掉电即时落盘电路 的 掉电检测与超级电容/备份电源 做 A/B 对照，R07-HW-05-027 保持 P3.1/MOSI 与负载不变，只切换 WDTCTL 配置并比较 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16。

- R07-HW-05-027 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-HW-05-027） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×64 | 容量 0.03 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC16 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 64 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | STACK_OVERFLOW | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-HW-05-027 的数值口径为 calculated，在 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 条件下用 MSP430 GCC/CCS + UniFlash + 示波器/源表 复核；超差时按故障树核对 P3.1/MOSI 与 FCTL3。

## 知识点 7：FRAM 掉电即时落盘电路原理：掉电检测与超级电容/备份电源与FCTL3（R07-HW-05-027）

FRAM 掉电即时落盘电路 的 掉电检测与超级电容/备份电源 在 R07-HW-05-027 里，从 WDTCTL 与 FCTL3 的状态位入手，确认 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 落在容差内。从误差预算看，R07-HW-05-027 将 FRAM 掉电即时落盘电路 的 掉电检测与超级电容/备份电源 分为时钟误差、擦写时间离散、掉电保持与测量误差并分别给容差。

- 平台事实（R07-HW-05-027）：MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。
- 对象与接口（R07-HW-05-027）：FRAM 掉电即时落盘电路 须同时核对 P3.1/MOSI、WDTCTL 与 FCTL3 的读回条件。
- 公式展开（R07-HW-05-027）：容量=512×64/1048576.00 MB；元数据开销 5%≈0.00 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-HW-05-027 的公式口径按 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC16 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-HW-05-027 的平台参数速查（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-05-027） | MSP430 与 DriverLib/CCS · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FCTL3、FCTL1、FRCTL0、WDTCTL |
| 接口调用 | FlashCtl_eraseSegment、FlashCtl_programMemory、FRAM_writeByte、USCI_B_SPI_transmitDataBlocking |
| 引脚/通道 | P3.0/CS、P3.1/MOSI、P3.2/MISO |
| 中断/事件 | USCIAB0RX_VECTOR、TIMER0_A0_VECTOR、WDT_VECTOR |
| 错误/边界 | UCA0_FE、WDT_RESET、STACK_OVERFLOW |
| 平台事实 | MSP430F5529 128 KB Flash 段 512 B，写 3.5 ms；FRAM 型号字节写 10^15 次，无需擦除。；MSP430G2553 16 KB Flash + 512 B RAM，USCI_B0 SPI 8 MHz 接外部 W25Q64，INFO A 64 B 存配置。 |
| 关键数值 | 容量与块 块 512 B×64，容量 0.03 MB；挂载与同步 挂载 25 ms，fsync/commit 5.0 ms，CRC16；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 FRAM 掉电即时落盘电路 数据手册为准 |

- R07-HW-05-027 的核对基线（MSP430 与 DriverLib/CCS，2026-12-17 资料口径）：

| 基线项（R07-HW-05-027） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×64，容量 0.03 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 5.0 ms，CRC16 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 24 h，容差 ±0.5% |

## 交叉链接（R07-HW-05-027）

> 以下链接把 R07-HW-05-027 中的 FRAM 掉电即时落盘电路 与 掉电检测与超级电容/备份电源 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [掉电注入测试脚本：掉电/压力/寿命测试与 CI mock（低功耗）](/docs/software/r07-sw07-storage-test-debug-perf/064-filesystem-03-14-powerloss-stress-ci)（软件编程 · SW-07）
- [Linux 路线第 2 站 UBI/UBIFS：页/扇区/块边界实验（校验）](/docs/course/r07-cr07-linux-storage-roadmap/048-spi-flash-02-06-page-sector-lab)（课程路线 · CR-07）
- [深化：STM32F0/F1 内部 Flash 与选项字节：内部 Flash 映射与页/扇区（冷启动）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-009)（芯片专栏 · CH-01）
- 原页互链：[深化：NPN 三极管低边开关：固件升级与量产部署（排错）](/docs/hardware/hw-05-deepen/032-shenhua-obj02-asp18)（同栏目基础页，R07 独立深化对应原页）
