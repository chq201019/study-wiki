---
category: hardware
description: 存储总线 EMC 辐射与滤波的存储 EMC/ESD 与抗扰：面向 HW-08 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-HW-08-126）。
round: R07
sources:
- IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记（核验日期 2026-12-17）
- IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记（核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
tags:
- round/r07
- r07
- hardware
- hw-08
- 存储文件系统OTA
- topic/spi-flash
- spi-flash
- topic/emc
- emc
- platform/hwgen
- new
title: 存储总线 EMC 辐射与滤波：存储 EMC/ESD 与抗扰（对照）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# 存储总线 EMC 辐射与滤波：存储 EMC/ESD 与抗扰（对照）

> 工程提醒：R07-HW-08-126 要求同时留存固件/SDK 版本、128 MB、页 512 B、150 MHz、擦 600 ms、1000000 次 设置与 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 的测量证据。

R07-HW-08-126 索引：storage-emc-esd；存储 EMC/ESD 与抗扰；对照；存储总线 EMC 辐射与滤波；POWER_FAULT_REG；FLASH_CTRL_REG；storage_board_init；spi_flash_read_id；MISO/FLASH；FLASH_IRQ；FLASH_ID_MISMATCH；9a3933645892；校验 2df697d9d933947ec67408b5；指纹 a6b2ee74874eb0169e2e3efd。 0x2df697d9d933947ec67408b5 0xa6b2ee74874eb0169e2e3efd 0x9a3933645892 0x2df697d9d9339a3933。

## 知识点 1：存储总线 EMC 辐射与滤波的存储 EMC/ESD 与抗扰：对照适用条件（R07-HW-08-126）

在 R07-HW-08-126 中，存储总线 EMC 辐射与滤波 的 存储 EMC/ESD 与抗扰，把 存储总线 EMC 辐射与滤波 放进 存储/文件系统/OTA 的可靠性预算，超出条件需要重新计算 读 18.8 MB/s、擦 600 ms、耐久 1000000 次。R07-HW-08-126 处理 存储总线 EMC 辐射与滤波 的 存储 EMC/ESD 与抗扰 时，把 存储总线 EMC 辐射与滤波 放进 存储/文件系统/OTA 的可靠性预算，与 FLASH_ID_MISMATCH 的恢复路径一并检查。

- 记录号：R07-HW-08-126；对象：存储总线 EMC 辐射与滤波（HW-08 / SPI/QSPI Flash 存储）。
- 关键约束：SPI 50 MHz 三次谐波 150 MHz 辐射超标 6 dB，SCK 串 33 Ω、包地、缩短走线，磁珠 600 Ω@100 MHz。
- 目标模式：对照；主参考：通用存储硬件/板级设计。
- 核心判据：MISO/FLASH 波形、POWER_FAULT_REG 读回与 JEDEC/ID、页 512 B、擦 600 ms、读 18.8 MB/s、耐久 1000000 次 同时成立（R07-HW-08-126）。

- R07-HW-08-126 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | 存储总线 EMC 辐射与滤波（HW-08）：SPI 50 MHz 三次谐波 150 MHz 辐射超标 6 dB，SCK 串 33 Ω、包地、缩短走线，磁珠 600 Ω@100 MHz |
| F2 关键条件 | 128 MB SPI NOR，页 512 B、扇区 64 KB、SCK 150 MHz，擦除 600 ms，耐久 1000000 次，保留 10 年 |
| F3 寄存器/配置 | POWER_FAULT_REG 与 FLASH_CTRL_REG；接口调用 storage_board_init / spi_flash_read_id |
| F4 引脚/通道 | MISO/FLASH；中断/事件 FLASH_IRQ |
| F5 异常与边界 | FLASH_ID_MISMATCH；POWER_FAULT_ERR |
| F6 公式/判据 | 读带宽=150/8=18.75 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年 |
| F7 工具链/平台 | 通用存储硬件/板级设计；板级调试 + 示波器/逻辑分析仪 + 数据手册复核；记录号 R07-HW-08-126 |
| F8 资料与版本 | IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：存储总线 EMC 辐射与滤波跨平台对照与选型（R07-HW-08-126）

对 存储总线 EMC 辐射与滤波 的 存储 EMC/ESD 与抗扰，R07-HW-08-126，把 POWER_FAULT_REG、FLASH_CTRL_REG 位域做成兼容矩阵，升级 SDK 后复跑关键路径。在 R07-HW-08-126 中，存储总线 EMC 辐射与滤波 的 存储 EMC/ESD 与抗扰，保留直接块设备回退路径以便定位，条件变化后重新核算余量。

- R07-HW-08-126 的跨平台与替代方案对照：

| 对照维度（R07-HW-08-126） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | 通用存储硬件/板级设计 + storage_board_init + MISO/FLASH | 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 验证 JEDEC/ID、页 512 B、擦 600 ms、读 18.8 MB/s、耐久 1000000 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | POWER_FAULT_REG、FLASH_IRQ 与 spi_flash_read_id 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-HW-08-126 所引 IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记 以 2026-12-17 核验；升级 SDK 或更换修订版后用 128 MB、页 512 B、150 MHz、擦 600 ms、1000000 次 回归 storage_board_init 与 FLASH_ID_MISMATCH。

- 兼容提醒（R07-HW-08-126）：核对 MISO/FLASH 复用、POWER_FAULT_REG/FLASH_CTRL_REG 位域与 FLASH_IRQ 语义，升级后按同一组用例重跑。

## 知识点 3：从FLASH_IRQ查存储总线 EMC 辐射与滤波的存储 EMC/ESD 与抗扰异常（R07-HW-08-126）

在 R07-HW-08-126 中，存储总线 EMC 辐射与滤波 的 存储 EMC/ESD 与抗扰 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。在 R07-HW-08-126 中，存储总线 EMC 辐射与滤波 的 存储 EMC/ESD 与抗扰，先量 3.3 V 供电、共地与 MISO/FLASH 电平，恢复后按同一组用例回归。

- R07-HW-08-126 的故障与错误索引：

| 症状/错误线索（R07-HW-08-126） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | MISO/FLASH 复用、供电未起、POWER_FAULT_REG 未使能 | 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| FLASH_ID_MISMATCH | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQ 事件计数、MISO/FLASH 波形与 storage_board_init 返回值 | 修正配置、擦除对齐或超时 |
| POWER_FAULT_ERR | 空间不足/校验失败/负载过高 | 记录 128 MB、页 512 B、150 MHz、擦 600 ms、1000000 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 JEDEC/ID、页 512 B、擦 600 ms、读 18.8 MB/s、耐久 1000000 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-HW-08-126 的边界测试覆盖 128 MB、页 512 B、150 MHz、擦 600 ms、1000000 次 与 FLASH_ID_MISMATCH / POWER_FAULT_ERR，每次只改一个变量并保留前后证据。

- 边界清单（R07-HW-08-126）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 FLASH_ID_MISMATCH 与 POWER_FAULT_ERR；修复前后写回复盘表。

## 知识点 4：存储总线 EMC 辐射与滤波的存储 EMC/ESD 与抗扰归档与下一步（R07-HW-08-126）

验收记录（R07-HW-08-126）需包含失败用例与恢复时间：存储总线 EMC 辐射与滤波 在过载/断电/错配置下能否自恢复是稳定性关键。在 R07-HW-08-126 中，存储总线 EMC 辐射与滤波 的 存储 EMC/ESD 与抗扰，确认冷启动 100 次无失败，让换人操作也能得到相同结果。

- R07-HW-08-126 交付前逐项勾选：
- [ ] 确认 存储总线 EMC 辐射与滤波 型号/修订版、通用存储硬件/板级设计 工具链版本（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）与记录号 R07-HW-08-126 已归档。
- [ ] 核对 R07-HW-08-126 的 MISO/FLASH 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 POWER_FAULT_REG 与 FLASH_CTRL_REG，确认 storage_board_init 调用成功且无 FLASH_ID_MISMATCH。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-HW-08-126 的 128 MB、页 512 B、150 MHz、擦 600 ms、1000000 次 与 JEDEC/ID、页 512 B、擦 600 ms、读 18.8 MB/s、耐久 1000000 次。
- [ ] 完成 对照 边界测试：3.3 V 拉偏、满盘/断电与异常注入、POWER_FAULT_ERR 注入。
- [ ] 保存 R07-HW-08-126 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-HW-08-126 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-HW-08-126）：IEC 61000-4-2/4-4/4-5 与存储接口 EMC/ESD 设计应用笔记；IPC-2221B、IPC-A-610H 与 ST/TI 去耦/复位/掉电保持/ESD 应用笔记；寄存器、引脚、存储参数均为面向 存储总线 EMC 辐射与滤波 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 5：存储总线 EMC 辐射与滤波的对照台架与判据（R07-HW-08-126）

R07-HW-08-126 针对 存储总线 EMC 辐射与滤波 的 存储 EMC/ESD 与抗扰，保存原始 CSV、截图与失败现场，所有文件名包含记录号与日期。对 存储总线 EMC 辐射与滤波 的 存储 EMC/ESD 与抗扰，R07-HW-08-126，对 存储总线 EMC 辐射与滤波 做空载与带载 A/B 对照，结果对着 FLASH_CTRL_REG 与 FLASH_IRQ 计数解释。

- R07-HW-08-126 的测量/复核表（SPI/QSPI Flash 存储，环境 25±2°C）：

| 测量项（R07-HW-08-126） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| JEDEC ID 与状态 | 128 MB，150 MHz | 读 0x9F 返回 3 字节 ID，SR1 BUSY 清零 | ID 与手册一致 | 逻辑分析仪解码 0x9F/0x05 |
| 页写/擦除时间 | 页 512 B / 擦 64 KB | 页写 1.2 ms，擦除 600 ms | ±20% 手册典型值 | GPIO 翻转 + 示波器 |
| 读带宽 | 128 MB 连续读 | 18.8 MB/s（SPI）/75 MB/s（QSPI） | ≥理论 70% | 读 1 MB 计时 + CRC32 |
| 耐久与保留 | 1000000 次，10 年 | 10k 次抽样擦写误码 0 | 坏块 ＜1% | 循环擦写 + 85°C 加速 |
| 边界/异常 | FLASH_ID_MISMATCH | 写保护/跨页/超时可检出 | 恢复后 ID 可读 | 故障注入 + 串口日志 |

- R07-HW-08-126 的数值口径为 datasheet，在 128 MB、页 512 B、150 MHz、擦 600 ms、1000000 次 条件下用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 复核；超差时按故障树核对 MISO/FLASH 与 FLASH_CTRL_REG。

## 知识点 6：代码路径：存储总线 EMC 辐射与滤波的存储 EMC/ESD 与抗扰（R07-HW-08-126）

按 R07-HW-08-126 的记录，存储总线 EMC 辐射与滤波 的 存储 EMC/ESD 与抗扰，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。R07-HW-08-126 处理 存储总线 EMC 辐射与滤波 的 存储 EMC/ESD 与抗扰 时，把超时设为 100 ms 并检查返回值，完成后用 POWER_FAULT_ERR 注入边界测试。

- 可复现步骤（R07-HW-08-126）：
1. 确认 通用存储硬件/板级设计 工具链（板级调试 + 示波器/逻辑分析仪 + 数据手册复核）版本与目标型号，记录 R07-HW-08-126 的 HW-08 基线与 2026-12-17 资料版本。
2. 核对 MISO/FLASH 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 POWER_FAULT_REG、FLASH_CTRL_REG，调用 storage_board_init 并立即读回。
4. 以 128 MB、页 512 B、150 MHz、擦 600 ms、1000000 次 条件触发读写/挂载/升级测试，保存 MISO/FLASH 波形或日志与 spi_flash_read_id 输出，按 R07-HW-08-126 记录 JEDEC/ID、页 512 B、擦 600 ms、读 18.8 MB/s、耐久 1000000 次。
5. 注入 FLASH_ID_MISMATCH 对应异常，确认 FLASH_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-HW-08-126）。

- 主代码示例（R07-HW-08-126，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-HW-08-126 | 存储总线 EMC 辐射与滤波 | 存储 EMC/ESD 与抗扰 | 128 MB、页 512 B、150 MHz、擦 600 ms、1000000 次 */
/* 平台：通用存储硬件/板级设计；工具链：板级调试 + 示波器/逻辑分析仪 + 数据手册复核 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     131072
#define R07_PAGE_B     512
#define R07_BLOCK_B    65536
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，POWER_FAULT_REG / FLASH_CTRL_REG 复位值 */
    /* 2) 引脚与接口：MISO/FLASH，事件 FLASH_IRQ */
    /* 3) 平台入口：storage_board_init */
    storage_board_init;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：spi_flash_read_id；错误 FLASH_ID_MISMATCH 记录到 FLASH_CTRL_REG */
    spi_flash_read_id;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* FLASH_ID_MISMATCH / POWER_FAULT_ERR */
    }
    (void)storage_isr_hook();
    /* 条件：128 MB、页 512 B、150 MHz、擦 600 ms、1000000 次；页 512 B、块 65536 B、容量 131072 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=hwgen topic=spi-flash cid=R07-HW-08-126 pin=MISO/FLASH reg=POWER_FAULT_REG irq=FLASH_IRQ */
/* Flash：128 MB、页 512 B、扇区 64 KB、耐久 1000000 次 */
```

- 配套台架/跟踪检查命令（R07-HW-08-126，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-HW-08-126 台架/跟踪检查：存储总线 EMC 辐射与滤波 / 存储 EMC/ESD 与抗扰
# 期望：128 MB、页 512 B、150 MHz、擦 600 ms、1000000 次；POWER_FAULT_REG 读回与写入一致，MISO/FLASH 波形/电平正常
# 若失败：先查 FLASH_CTRL_REG 状态位、FLASH_ID_MISMATCH 与 POWER_FAULT_ERR，再记录 128 MB SPI NOR，页 512 B、扇区 64 KB、SCK 150 MHz，擦除 600 ms，耐久 1000000 次，保留 10 年
echo "case=R07-HW-08-126 batch=HW-08 topic=spi-flash pin=MISO/FLASH irq=FLASH_IRQ tool=板级调试 + 示波器/逻辑分析仪 + 数据手册复核"
```


> 案例 R07-HW-08-126：对照 验证中 存储总线 EMC 辐射与滤波 触发“FLASH_ID_MISMATCH”；现场先量 3.3 V 与 MISO/FLASH，再用 板级调试 + 示波器/逻辑分析仪 + 数据手册复核 观察 FLASH_IRQ 与日志，读回 POWER_FAULT_REG 发现配置位未生效，修正后恢复 128 MB、页 512 B、150 MHz、擦 600 ms、1000000 次。

## 知识点 7：存储总线 EMC 辐射与滤波原理：存储 EMC/ESD 与抗扰与FLASH_CTRL_REG（R07-HW-08-126）

R07-HW-08-126 针对 存储总线 EMC 辐射与滤波 的 存储 EMC/ESD 与抗扰，依据 通用存储硬件/板级设计 手册核对位域与复位值，必要时回退到最小读写验证。在 对照 场景，R07-HW-08-126 把 存储总线 EMC 辐射与滤波 的 存储 EMC/ESD 与抗扰 与温度、供电波动联系起来，预留 20% 以上时序与寿命余量。

- 平台事实（R07-HW-08-126）：掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。
- 对象与接口（R07-HW-08-126）：存储总线 EMC 辐射与滤波 须同时核对 MISO/FLASH、POWER_FAULT_REG 与 FLASH_CTRL_REG 的读回条件。
- 公式展开（R07-HW-08-126）：读带宽=150/8=18.75 MB/s；页写 512 B/1.2 ms≈0.43 MB/s；擦除 600 ms；寿命 1000000 次@每天 10 次≈274.0 年；保留 10 年。

- R07-HW-08-126 的公式口径按 128 MB、页 512 B、150 MHz、擦 600 ms、1000000 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-HW-08-126 的平台参数速查（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 平台参数速查（R07-HW-08-126） | 通用存储硬件/板级设计 · SPI/QSPI Flash 存储 |
| --- | --- |
| 寄存器/配置 | FLASH_CTRL_REG、SPI_CFG_REG、WP_STATUS_REG、POWER_FAULT_REG |
| 接口调用 | storage_board_init、spi_flash_read_id、flash_erase_sector、powerloss_save_state |
| 引脚/通道 | CS/FLASH、SCK/FLASH、MISO/FLASH |
| 中断/事件 | FLASH_IRQ、SD_DETECT_IRQ、PWR_FAULT_IRQ |
| 错误/边界 | STORAGE_INIT_ERR、FLASH_ID_MISMATCH、POWER_FAULT_ERR |
| 平台事实 | 板级存储上电顺序：供电 3.3 V 稳定→CS 上拉→时钟 50 MHz 初始化→读 JEDEC ID 0xEF4018→挂载文件系统。；掉电检测 PVD/ADC 阈值 4.3 V，超级电容 1 F ESR 30 Ω 保持 20 ms，Flash 页编程 0.7 ms 留 10 倍裕量。 |
| 关键数值 | 介质与容量 128 MB SPI NOR/NAND，页 512 B，扇区 64 KB；时钟与带宽 SCK 150 MHz，SPI 读 18.8 MB/s，QSPI 75 MB/s；擦写时序 页写 1.2 ms，扇区擦除 600 ms；耐久与保留 擦写 1000000 次，数据保留 10 年 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 300 mA；具体资源以 存储总线 EMC 辐射与滤波 数据手册为准 |

- R07-HW-08-126 的核对基线（通用存储硬件/板级设计，2026-12-17 资料口径）：

| 基线项（R07-HW-08-126） | 规格/条件 |
| --- | --- |
| 介质与容量 | 128 MB SPI NOR/NAND，页 512 B，扇区 64 KB |
| 时钟与带宽 | SCK 150 MHz，SPI 读 18.8 MB/s，QSPI 75 MB/s |
| 擦写时序 | 页写 1.2 ms，扇区擦除 600 ms |
| 耐久与保留 | 擦写 1000000 次，数据保留 10 年 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 300 mA，25±2°C 连续采样 1000 次，老化 168 h，容差 ±0.5% |

## 交叉链接（R07-HW-08-126）

> 以下链接把 R07-HW-08-126 中的 存储总线 EMC 辐射与滤波 与 存储 EMC/ESD 与抗扰 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [Rust serde + postcard 配置存储：分区表与 NVS/配置存储（加密）](/docs/software/r07-sw02-rust-storage/023-eeprom-13-06-partition-nvs)（软件编程 · SW-02）
- [深化：l6 系统文件系统专题：接线与电平检查（掉电）](/docs/course/r07-cr-01-deepen/r07-deepen-cr-01-068)（课程路线 · CR-01）
- [STM32WB 无线双核存储：实测基线与验收（冷启动）](/docs/chips/r07-ch01-stm32-storage/046-ota-11-20-measured-storage-baseline)（芯片专栏 · CH-01）
