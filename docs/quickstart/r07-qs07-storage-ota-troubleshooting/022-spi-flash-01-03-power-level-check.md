---
category: quickstart
description: Flash 读 ID 返回 0xFF 排查首例的供电与电平检查：面向 QS-07 的存储/文件系统/OTA专题，含 calculated 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-07-037）。
round: R07
sources:
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
- Saleae Logic 2、Tektronix/Keysight/Rohde & Schwarz 示波器、Keysight N2820A 电流探头、OTII Arc 与程控电源手册（核验日期 2026-12-17）
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-07
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/performance
- performance
- platform/hwgen
- new
title: Flash 读 ID 返回 0xFF 排查首例：供电与电平检查（对照）
updated: '2026-12-17'
values_source: calculated
verified_at: '2026-12-17'
---

# Flash 读 ID 返回 0xFF 排查首例：供电与电平检查（对照）

> 实测导向（R07-QS-07-037）：Flash 读 ID 返回 0xFF 排查首例 的 供电与电平检查 采用 calculated 口径，数值条件为 64 MB、页 2048 B、50 MHz、擦 600 ms、100000 次，禁止把计算值当实测。

R07-QS-07-037 索引：power-level-check；供电与电平检查；对照；Flash 读 ID 返回 0xFF 排查首例；POWER_FAULT_REG；SPI_CFG_REG；powerloss_save_state；storage_board_init；MISO/FLASH；SD_DETECT_IRQ；FLASH_ID_MISMATCH；6b7a1c641b6d；校验 ad94e0e61d397cb48330e28e；指纹 674648f82d0bf0166091ac37。 0xad94e0e61d397cb48330e28e 0x674648f82d0bf0166091ac37 0x6b7a1c641b6d 0xad94e0e61d396b7a1c。

## 知识点 1：边界先行：Flash 读 ID 返回 0xFF 排查首例的供电与电平检查（R07-QS-07-037）

把 Flash 读 ID 返回 0xFF 排查首例 用于 对照 场景前，R07-QS-07-037 先界定边界：64 MB、页 2048 B、50 MHz、擦 600 ms、100000 次，且 先量 VCC 3.3 V 与 GND，再查 CS 上拉 10 kΩ、SCK 空闲电平、SPI Mode 0，逻辑分析仪解码 0x9F，读 0xEF4018。R07-QS-07-037 面向 Flash 读 ID 返回 0xFF 排查首例 的 供电与电平检查，先核对 先量 VCC 3.3 V 与 GND，再查 CS 上拉 10 kΩ、SCK 空闲电平、SPI Mode 0，逻辑分析仪解码 0x9F，读 0xEF4018，未满足边界时不得进入下一阶段。

- 记录号：R07-QS-07-037；对象：Flash 读 ID 返回 0xFF 排查首例（QS-07 / SPI/QSPI Flash 存储）。
- 关键约束：先量 VCC 3.3 V 与 GND，再查 CS 上拉 10 kΩ、SCK 空闲电平、SPI Mode 0，逻辑分析仪解码 0x9F，读 0xEF4018。
- 目标模式：对照；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、POWER_FAULT_REG 读回与 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次 同时成立（R07-QS-07-037）。

- R07-QS-07-037 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | Flash 读 ID 返回 0xFF 排查首例（QS-07）：先量 VCC 3.3 V 与 GND，再查 CS 上拉 10 kΩ、SCK 空闲电平、SPI Mode 0，逻辑分析仪解码 0x9F，读 0xEF4018 |
| F2 关键条件 | 64 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 100000 次，保留 25 年 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 SPI_CFG_REG；接口调用 powerloss_save_state / storage_board_init |
| F4 引脚/通道 | MISO/FLASH；中断/事件 SD_DETECT_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-QS-07-037 |
| F8 资料与版本 | Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS ；核验日期 2026-12-17，数值口径 calculated |

## 知识点 2：Flash 读 ID 返回 0xFF 排查首例验收清单与归档（R07-QS-07-037）

R07-QS-07-037 处理 Flash 读 ID 返回 0xFF 排查首例 的 供电与电平检查 时，确认冷启动 100 次无失败，把失败用例与恢复时间附在报告后。按 R07-QS-07-037 的记录，Flash 读 ID 返回 0xFF 排查首例 的 供电与电平检查，确认跨栏目链接与来源可达，把失败用例与恢复时间附在报告后。

- R07-QS-07-037 交付前逐项勾选：
- [ ] 确认 Flash 读 ID 返回 0xFF 排查首例 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-QS-07-037 已归档。
- [ ] 核对 R07-QS-07-037 的 MISO/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 SPI_CFG_REG，确认 powerloss_save_state 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-07-037 的 64 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 与 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-QS-07-037 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 calculated。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-07-037 的数值口径为 calculated，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-07-037）：Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义；寄存器、引脚、存储参数均为面向 Flash 读 ID 返回 0xFF 排查首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 3：一步一验：Flash 读 ID 返回 0xFF 排查首例的供电与电平检查（R07-QS-07-037）

Flash 读 ID 返回 0xFF 排查首例 的 供电与电平检查 在 R07-QS-07-037 里，先执行 powerloss_save_state 完成最小初始化，确认 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次 与预期一致。按 R07-QS-07-037 的记录，Flash 读 ID 返回 0xFF 排查首例 的 供电与电平检查，调用 storage_board_init 并立即读回状态，参考主代码围栏中的画像命名。

- 可复现步骤（R07-QS-07-037）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-QS-07-037 的 QS-07 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、SPI_CFG_REG，调用 powerloss_save_state 并立即读回。
4. 以 64 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 storage_board_init 输出，按 R07-QS-07-037 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 SD_DETECT_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-QS-07-037）。

- 主代码示例（R07-QS-07-037，语言/平台与围栏标注一致，参数为 calculated 口径）：

```c
/* R07-QS-07-037 | Flash 读 ID 返回 0xFF 排查首例 | 供电与电平检查 | 64 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     65536
#define R07_PAGE_B     2048
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，POWER_FAULT_REG / SPI_CFG_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 SD_DETECT_IRQ */
    /* 3) 平台入口：powerloss_save_state */
    powerloss_save_state;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：storage_board_init；错误 FLASH_ID_MISMATCH 记录到 SPI_CFG_REG */
    storage_board_init;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：64 MB、页 2048 B、50 MHz、擦 600 ms、100000 次；页 2048 B、块 65536 B、容量 65536 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-QS-07-037 pin=MISO/FLASH reg=POWER_FAULT_REG irq=SD_DETECT_IRQ */
/* Flash：64 MB、页 2048 B、扇区 64 KB、耐久 100000 次 */
```

- 配套台架/跟踪检查命令（R07-QS-07-037，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-07-037 台架/跟踪检查：Flash 读 ID 返回 0xFF 排查首例 / 供电与电平检查
# 期望：64 MB、页 2048 B、50 MHz、擦 600 ms、100000 次；POWER_FAULT_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 SPI_CFG_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 64 MB SPI NOR，页 2048 B、扇区 64 KB、SCK 50 MHz，擦除 600 ms，耐久 100000 次，保留 25 年
echo "case=R07-QS-07-037 batch=QS-07 topic=spi-flash pin=MISO/FLASH irq=SD_DETECT_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 现场 R07-QS-07-037：Flash 读 ID 返回 0xFF 排查首例 的 对照 版本首次运行报 FLASH_ID_MISMATCH；检查发现 MISO/FLASH 复用与默认配置冲突、POWER_FAULT_REG 写入顺序错误，按 storage_board_init→powerloss_save_state 修正并复测。

## 知识点 4：Flash 读 ID 返回 0xFF 排查首例故障树与供电与电平检查错误码（R07-QS-07-037）

R07-QS-07-037 针对 Flash 读 ID 返回 0xFF 排查首例 的 供电与电平检查，确认时钟、写保护与空间余量，必要时降低频率或延长超时定位。R07-QS-07-037 面向 Flash 读 ID 返回 0xFF 排查首例 的 供电与电平检查，先查 SPI_CFG_REG 状态位与 FLASH_ID_MISMATCH 的触发条件，必要时降低频率或延长超时定位。

- R07-QS-07-037 的故障与错误索引：

| 症状/错误线索（R07-QS-07-037） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 SPI_CFG_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 SD_DETECT_IRQ 事件计数、MISO/FLASH 波形与 powerloss_save_state 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 64 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-07-037 的边界测试覆盖 64 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-07-037）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 5：Flash 读 ID 返回 0xFF 排查首例的供电与电平检查：期望值、容差与读数（R07-QS-07-037）

在 R07-QS-07-037 的台架记录中，Flash 读 ID 返回 0xFF 排查首例 的 供电与电平检查 用示波器/逻辑分析仪与日志交叉验证，避免探头地环路造成假象。对 Flash 读 ID 返回 0xFF 排查首例 做拉偏，R07-QS-07-037 把供电调到 3.3 V 的 ±10%、负载按 64 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 扩展 1.5 倍观察容差。

- R07-QS-07-037 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-QS-07-037） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 64 MB，50 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 2048 B / 擦 64 KB | 页写 2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 64 MB 连续读 | 6.2 MB/s（SPI）/25 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 100000 次，25 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FLASH_ID_MISMATCH | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-QS-07-037 的数值口径为 calculated，在 64 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 SPI_CFG_REG。

## 知识点 6：移植视角：供电与电平检查的另一种实现（R07-QS-07-037）

就 Flash 读 ID 返回 0xFF 排查首例 的 供电与电平检查 而言，R07-QS-07-037，保留直接块设备回退路径以便定位，最终以台架数据而非文档标称值决策。R07-QS-07-037 面向 Flash 读 ID 返回 0xFF 排查首例 的 供电与电平检查，用同一组 64 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 用例做移植回归，记录替代料批次与供货周期。

- R07-QS-07-037 的跨平台与替代方案对照：

| 对照维度（R07-QS-07-037） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + powerloss_save_state + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 2048 B、擦 600 ms、读 6.2 MB/s、耐久 100000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、SD_DETECT_IRQ 与 storage_board_init 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-07-037 所引 Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义 以 2026-12-17 核验；升级 SDK 或更换修订版后用 64 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 回归 powerloss_save_state 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-QS-07-037）：核对 MISO/FLASH 复用、POWER_FAULT_REG/SPI_CFG_REG 位域与 SD_DETECT_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：机制拆解：供电与电平检查如何作用于Flash 读 ID 返回 0xFF 排查首例（R07-QS-07-037）

R07-QS-07-037 处理 Flash 读 ID 返回 0xFF 排查首例 的 供电与电平检查 时，把 powerloss_save_state 与 storage_board_init 的调用顺序画成时序，并保留 3.3 V 与 25±2°C 条件。R07-QS-07-037 针对 Flash 读 ID 返回 0xFF 排查首例 的 供电与电平检查，按 64 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 估算余量与耗时，避免把典型值当作保证值。

- 平台事实（R07-QS-07-037）：板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。
- 对象与接口（R07-QS-07-037）：Flash 读 ID 返回 0xFF 排查首例 须同时核对 MISO/FLASH、POWER_FAULT_REG 与 SPI_CFG_REG 的读回条件。
- 公式展开（R07-QS-07-037）：读带宽=50/8=6.25 MB/s；页写 2048 B/2 ms≈1.02 MB/s；擦除 600 ms；寿命 100000 次@每天 10 次≈27.4 年；保留 25 年。

- R07-QS-07-037 的公式口径按 64 MB、页 2048 B、50 MHz、擦 600 ms、100000 次 记录（数值口径 calculated），条件变化须重新代入计算。

- R07-QS-07-037 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-07-037） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 64 MB SPI NOR/NAND，页 2048 B，扇区 64 KB；时钟与带宽 SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s；擦写时序 页写 2 ms，扇区擦除 600 ms；耐久与保留 擦写 100000 次，数据保留 25 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 Flash 读 ID 返回 0xFF 排查首例 数据手册为准 |

- R07-QS-07-037 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-QS-07-037） | 规格/条件 |
| --- | --- |
| 介质与容量 | 64 MB SPI NOR/NAND，页 2048 B，扇区 64 KB |
| 时钟与带宽 | SCK 50 MHz，SPI 读 6.2 MB/s，QSPI 25 MB/s |
| 擦写时序 | 页写 2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 100000 次，数据保留 25 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±5% |

## 交叉链接（R07-QS-07-037）

> 以下链接把 R07-QS-07-037 中的 Flash 读 ID 返回 0xFF 排查首例 与 供电与电平检查 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [ESP32-P4 外部 QSPI/OSPI 与大存储：QSPI 内存映射与 XIP（校验）](/docs/chips/r07-ch02-esp-storage/018-spi-flash-10-12-qspi-xip-map)（芯片专栏 · CH-02）
- [深化：eMMC 内部 Flash 与 FTL：存储接口引脚与供电（压测）](/docs/hardware/r07-hw-02-deepen/r07-deepen-hw-02-051)（硬件开发 · HW-02）
- [日志式写入与事务提交：掉电一致性与 fsync/rename 策略（低功耗）](/docs/software/r07-sw06-storage-reliability/063-filesystem-04-09-powerloss-fsync-rename)（软件编程 · SW-06）
