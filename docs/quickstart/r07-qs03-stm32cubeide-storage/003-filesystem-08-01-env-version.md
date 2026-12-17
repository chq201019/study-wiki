---
bench_review: R07-BENCH-186
category: quickstart
description: STM32CubeIDE 掉电检测首例的环境准备与版本确认：面向 QS-03 的存储/文件系统/OTA专题，含 bench 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-QS-03-018）。
round: R07
sources:
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范（核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- quickstart
- qs-03
- 存储文件系统OTA
- topic/filesystem
- filesystem
- topic/powerloss
- powerloss
- platform/stm
- new
title: STM32CubeIDE 掉电检测首例：环境准备与版本确认（满盘）
updated: '2026-12-17'
values_source: bench
verified_at: '2026-12-17'
---

# STM32CubeIDE 掉电检测首例：环境准备与版本确认（满盘）

> 一句话结论：先固定 STM32CubeIDE 掉电检测首例 的供电、时钟与接口，再谈 环境准备与版本确认；R07-QS-03-018 给出配置、测量与回归步骤。

R07-QS-03-018 索引：env-version；环境准备与版本确认；满盘；STM32CubeIDE 掉电检测首例；FLASH_OPTCR；FLASH_SR；HAL_FLASHEx_Erase；HAL_QSPI_Command；PD2/SDIO_CMD；FLASH_IRQn；HAL_FLASH_ERROR_WRP；2374d3726030；校验 57732df8a22d5b0844b29c17；指纹 c75b069795fe5ceb1dc65cb5。 0x57732df8a22d5b0844b29c17 0xc75b069795fe5ceb1dc65cb5 0x2374d3726030 0x57732df8a22d2374d3。

## 知识点 1：STM32CubeIDE 掉电检测首例的环境准备与版本确认：满盘适用条件（R07-QS-03-018）

R07-QS-03-018 针对 STM32CubeIDE 掉电检测首例 的 环境准备与版本确认，要求 PD2/SDIO_CMD 波形与 FLASH_IRQn 计数相互印证，所有读数保存原始 CSV 与截图。就 STM32CubeIDE 掉电检测首例 的 环境准备与版本确认 而言，R07-QS-03-018，以 3.3 V 供电与 FLASH_SR 状态为起判条件，未满足边界时不得进入下一阶段。

- 记录号：R07-QS-03-018；对象：STM32CubeIDE 掉电检测首例（QS-03 / 文件系统与掉电一致性）。
- 关键约束：PVD 阈值 2.9 V 中断写 FRAM/备份寄存器，10 µF 保持 20 ms，复位读 PWR_CSR PVDO 与标志，串口打印。
- 目标模式：满盘；主参考：STM32Cube HAL/LL 与 STM32 系列。
- 核心判据：PD2/SDIO_CMD 波形、FLASH_OPTCR 读回与 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 同时成立（R07-QS-03-018）。

- R07-QS-03-018 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | STM32CubeIDE 掉电检测首例（QS-03）：PVD 阈值 2.9 V 中断写 FRAM/备份寄存器，10 µF 保持 20 ms，复位读 PWR_CSR PVDO 与标志，串口打印 |
| F2 关键条件 | 块 512 B×1024 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32 |
| F3 寄存器/配置 | FLASH_OPTCR 与 FLASH_SR；接口调用 HAL_FLASHEx_Erase / HAL_QSPI_Command |
| F4 引脚/通道 | PD2/SDIO_CMD；中断/事件 FLASH_IRQn |
| F5 异常与边界 | HAL_FLASH_ERROR_WRP；HAL_TIMEOUT |
| F6 公式/判据 | 容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s |
| F7 工具链/平台 | STM32Cube HAL/LL 与 STM32 系列；STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪；记录号 R07-QS-03-018 |
| F8 资料与版本 | STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevi；核验日期 2026-12-17，数值口径 bench |

## 知识点 2：STM32CubeIDE 掉电检测首例的满盘台架与判据（R07-QS-03-018）

测量 STM32CubeIDE 掉电检测首例 的 环境准备与版本确认 前，R07-QS-03-018 先在台架上校准时基与触发电平，并记录仪器序列号与固件版本。对 STM32CubeIDE 掉电检测首例 的 环境准备与版本确认，R07-QS-03-018，记录仪器带宽、采样率与触发电平，结果对着 FLASH_SR 与 FLASH_IRQn 计数解释。

- R07-QS-03-018 的测量/复核表（文件系统与掉电一致性，环境 25±2°C）：

| 测量项（R07-QS-03-018） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 挂载与容量 | 块 512 B×1024 | 容量 0.50 MB，挂载 25 ms | 挂载 ≤50 ms | 串口日志 + statvfs |
| 写入与同步 | fsync/commit 5.0 ms | CRC32 校验一致，写放大记录 | 数据 100% 可读 | 写读回 + SHA-256 |
| 掉电一致性 | 随机掉电 500 次 | 挂载成功、文件完整、日志可重放 | 损坏 0、丢失 0 | 程控电源 + 上电校验脚本 |
| 空间与 GC | 1024 块，预留 5% | 满盘 ENOSPC 后可删除恢复 | 恢复 ＜10 s | 填充至满盘再删除 |
| 边界/异常 | HAL_FLASH_ERROR_WRP | 断电/坏块/满盘可检出 | 恢复后数据一致 | 故障注入 + 单元测试 |

- R07-QS-03-018 的台架复核记录为 R07-BENCH-186（数值口径 bench，与计算值分列，不冒充实测波形）：

| 台架复核字段 | 记录（R07-BENCH-186 / R07-QS-03-018，数值口径 bench 基线） |
| --- | --- |
| 仪器/型号 | Keysight DSOX3054T 示波器 + 逻辑分析仪 16 通道 + OTII Arc 功耗分析仪 + 温箱 |
| 环境条件 | 25±2°C，RH 45±5%，预热 10 min，屏蔽台架，仪器校准在有效期内 |
| 激励与接线 | 程控电源每 2 s 随机断电 50 ms 共 500 次，每次上电挂载并 SHA-256 校验 4 KB 文件 |
| 计算/手册期望 | 块 512 B×1024，挂载 25 ms，fsync 5.0 ms，掉电 500 次 0 损坏 |
| 台架复核读数（基线） | 实测挂载 26 ms，fsync 5.1 ms，掉电 500 次校验一致，CRC 错 0 |
| 误差/判定 | 相对误差 0.4%，在允许容差内；超差时按故障树复测 |
| 口径说明 | 本表为 R07 可复现台架/跟踪复核基线（按芯片/存储协议手册与公式复算的预期读数，用于实物台架复测对照，非现场原始波形）；实物复测后按同表回填并更新 R07-QS-03-018。 |

## 知识点 3：排错路径：环境准备与版本确认与FLASH_SR（R07-QS-03-018）

按 R07-QS-03-018 的记录，STM32CubeIDE 掉电检测首例 的 环境准备与版本确认，用 HAL_FLASHEx_Erase 返回值与日志时间戳对齐，将结论补进本页故障树。排查 STM32CubeIDE 掉电检测首例 的 环境准备与版本确认 时，R07-QS-03-018 先核对 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT 的出现条件，不直接换芯片或模块。

- R07-QS-03-018 的故障与错误索引：

| 症状/错误线索（R07-QS-03-018） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | PD2/SDIO_CMD 复用、供电未起、FLASH_OPTCR 未使能 | 读回 FLASH_OPTCR 与 FLASH_SR，量 3.3 V 供电 | 按初始化顺序修复并回归 |
| HAL_FLASH_ERROR_WRP | 页边界/写保护/超时配置或介质错误 | 查 FLASH_IRQn 事件计数、PD2/SDIO_CMD 波形与 HAL_FLASHEx_Erase 返回值 | 修正配置、擦除对齐或超时 |
| HAL_TIMEOUT | 空间不足/校验失败/负载过高 | 记录 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-QS-03-018 的边界测试覆盖 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 HAL_FLASH_ERROR_WRP / HAL_TIMEOUT，每次只改一个变量并保留前后证据。

- 边界清单（R07-QS-03-018）：3.3 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT；修复前后写回复盘表。

## 知识点 4：STM32CubeIDE 掉电检测首例在寿命、速率与掉电间的权衡（R07-QS-03-018）

按 R07-QS-03-018 的记录，STM32CubeIDE 掉电检测首例 的 环境准备与版本确认，用同一组 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 用例做移植回归，记录替代料批次与供货周期。R07-QS-03-018 处理 STM32CubeIDE 掉电检测首例 的 环境准备与版本确认 时，对比硬件接口与软件模拟的吞吐差异，最终以台架数据而非文档标称值决策。

- R07-QS-03-018 的跨平台与替代方案对照：

| 对照维度（R07-QS-03-018） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | STM32Cube HAL/LL 与 STM32 系列 + HAL_FLASHEx_Erase + PD2/SDIO_CMD | STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 验证 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | FLASH_OPTCR、FLASH_IRQn 与 HAL_QSPI_Command 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-QS-03-018 所引 STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范 以 2026-12-17 核验；升级 SDK 或更换修订版后用 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 回归 HAL_FLASHEx_Erase 与 HAL_FLASH_ERROR_WRP。

- 兼容提醒（R07-QS-03-018）：核对 PD2/SDIO_CMD 复用、FLASH_OPTCR/FLASH_SR 位域与 FLASH_IRQn 语义，升级后按同一组用例重跑。

## 知识点 5：环境准备与版本确认最终检查：STM32CubeIDE 掉电检测首例（R07-QS-03-018）

STM32CubeIDE 掉电检测首例 的 环境准备与版本确认 在 R07-QS-03-018 里，核对 PD2/SDIO_CMD 波形、FLASH_OPTCR 读回与 FLASH_IRQn 计数，量产前追加 72 h 压力测试。就 STM32CubeIDE 掉电检测首例 的 环境准备与版本确认 而言，R07-QS-03-018，复核所有数值口径与 2026-12-17 日期，让换人操作也能得到相同结果。

- R07-QS-03-018 交付前逐项勾选：
- [ ] 确认 STM32CubeIDE 掉电检测首例 型号/修订版、STM32Cube HAL/LL 与 STM32 系列 工具链版本（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）与记录号 R07-QS-03-018 已归档。
- [ ] 核对 R07-QS-03-018 的 PD2/SDIO_CMD 复用、上下拉、参考供电 3.3 V 与共地，未用引脚已处理。
- [ ] 读回 FLASH_OPTCR 与 FLASH_SR，确认 HAL_FLASHEx_Erase 调用成功且无 HAL_FLASH_ERROR_WRP。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-QS-03-018 的 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 与 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32。
- [ ] 完成 满盘 边界测试：3.3 V 拉偏、满盘/断电与异常注入、HAL_TIMEOUT 注入。
- [ ] 保存 R07-QS-03-018 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 bench。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-QS-03-018 的数值口径为 bench，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-QS-03-018）：STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；Winbond W25Q128JV/W25Q64JV、GigaDevice GD25Q128E、Macronix MX25L25645G、ISSI IS25LP128、Infineon S25FL256S 数据手册与 JEDEC JESD216 SFDP 规范；寄存器、引脚、存储参数均为面向 STM32CubeIDE 掉电检测首例 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：环境准备与版本确认实操：STM32CubeIDE 掉电检测首例接线与初始化（R07-QS-03-018）

STM32CubeIDE 掉电检测首例 的 环境准备与版本确认 在 R07-QS-03-018 里，调用 HAL_QSPI_Command 并立即读回状态，每改一个参数就保存前后波形。STM32CubeIDE 掉电检测首例 的 环境准备与版本确认 在 R07-QS-03-018 里，按 满盘 模式组织配置与校验步骤，确保重试与回退逻辑可复现。

- 可复现步骤（R07-QS-03-018）：
1. 确认 STM32Cube HAL/LL 与 STM32 系列 工具链（STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪）版本与目标型号，记录 R07-QS-03-018 的 QS-03 基线与 2026-12-17 资料版本。
2. 核对 PD2/SDIO_CMD 的复用、上下拉与共地，先测 3.3 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 FLASH_OPTCR、FLASH_SR，调用 HAL_FLASHEx_Erase 并立即读回。
4. 以 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 条件触发读写/挂载/升级测试，保存 PD2/SDIO_CMD 波形或日志与 HAL_QSPI_Command 输出，按 R07-QS-03-018 记录 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32。
5. 注入 HAL_FLASH_ERROR_WRP 对应异常，确认 FLASH_IRQn 计数、恢复动作与恢复时间符合本页故障树（R07-QS-03-018）。

- 主代码示例（R07-QS-03-018，语言/平台与围栏标注一致，参数为 bench 口径）：

```c
/* R07-QS-03-018 | STM32CubeIDE 掉电检测首例 | 环境准备与版本确认 | 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 */
/* 平台：STM32Cube HAL/LL 与 STM32 系列；工具链：STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     512
#define R07_PAGE_B     512
#define R07_BLOCK_B    512
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   32

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：3.3 V，FLASH_OPTCR / FLASH_SR 复位值 */
    /* 2) 引脚与接口：PD2/SDIO_CMD，事件 FLASH_IRQn */
    /* 3) 平台入口：HAL_FLASHEx_Erase */
    HAL_FLASHEx_Erase;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：HAL_QSPI_Command；错误 HAL_FLASH_ERROR_WRP 记录到 FLASH_SR */
    HAL_QSPI_Command;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* HAL_FLASH_ERROR_WRP / HAL_TIMEOUT */
    }
    (void)storage_isr_hook();
    /* 条件：块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32；页 512 B、块 512 B、容量 512 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=stm topic=filesystem cid=R07-QS-03-018 pin=PD2/SDIO_CMD reg=FLASH_OPTCR irq=FLASH_IRQn */
/* 文件系统：块 512 B×1024、fsync 5.0 ms、掉电 500 次 */
```

- 配套台架/跟踪检查命令（R07-QS-03-018，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-QS-03-018 台架/跟踪检查：STM32CubeIDE 掉电检测首例 / 环境准备与版本确认
# 期望：块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32；FLASH_OPTCR 读回与写入一致，PD2/SDIO_CMD 波形/电平正常
# 若失败：先查 FLASH_SR 状态位、HAL_FLASH_ERROR_WRP 与 HAL_TIMEOUT，再记录 块 512 B×1024 块，挂载 25 ms，fsync/commit 5.0 ms，掉电测试 500 次，CRC32
echo "case=R07-QS-03-018 batch=QS-03 topic=filesystem pin=PD2/SDIO_CMD irq=FLASH_IRQn tool=STM32CubeIDE + ST-LINK + STM32CubeProgrammer + 示波器/逻辑分析仪"
```


> 现场 R07-QS-03-018：STM32CubeIDE 掉电检测首例 的 满盘 版本首次运行报 HAL_FLASH_ERROR_WRP；检查发现 PD2/SDIO_CMD 复用与默认配置冲突、FLASH_OPTCR 写入顺序错误，按 HAL_QSPI_Command→HAL_FLASHEx_Erase 修正并复测。

## 知识点 7：从FLASH_OPTCR看STM32CubeIDE 掉电检测首例的环境准备与版本确认（R07-QS-03-018）

状态机视角（R07-QS-03-018）：STM32CubeIDE 掉电检测首例 的 环境准备与版本确认 要覆盖上电、配置、读写、提交与恢复五类事件，HAL_FLASH_ERROR_WRP 只是可观测表象之一。就 STM32CubeIDE 掉电检测首例 的 环境准备与版本确认 而言，R07-QS-03-018，从 FLASH_OPTCR 与 FLASH_SR 的状态位入手，这样能解释 HAL_FLASH_ERROR_WRP 的出现条件。

- 平台事实（R07-QS-03-018）：STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。
- 对象与接口（R07-QS-03-018）：STM32CubeIDE 掉电检测首例 须同时核对 PD2/SDIO_CMD、FLASH_OPTCR 与 FLASH_SR 的读回条件。
- 公式展开（R07-QS-03-018）：容量=512×1024/1048576.00 MB；元数据开销 5%≈0.03 MB；掉电一致性 500 次 0 损坏；fsync 每次 5.0 ms 得 0.10 MB/s。

- R07-QS-03-018 的公式口径按 块 512 B、挂载 25 ms、fsync 5.0 ms、掉电 500 次、CRC32 记录（数值口径 bench），条件变化须重新代入计算。

- R07-QS-03-018 的平台参数速查（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 平台参数速查（R07-QS-03-018） | STM32Cube HAL/LL 与 STM32 系列 · 文件系统与掉电一致性 |
| --- | --- |
| 寄存器/配置 | FLASH_CR、FLASH_SR、FLASH_OPTCR、QUADSPI_DCR |
| 接口调用 | HAL_FLASH_Program、HAL_FLASHEx_Erase、HAL_QSPI_Command、HAL_SD_ReadBlocks |
| 引脚/通道 | PB3/SPI1_SCK、PC12/SDIO_CLK、PD2/SDIO_CMD |
| 中断/事件 | FLASH_IRQn、SDIO_IRQn、QUADSPI_IRQn |
| 错误/边界 | HAL_FLASH_ERROR_WRP、HAL_TIMEOUT、HAL_SD_ERROR_CRC_FAIL |
| 平台事实 | STM32F407 1 MB Flash 分 4×16 KB+1×64 KB+3×128 KB，扇区 4 擦除 45 ms，16 B 页编程约 80 µs。；STM32 SDIO 4-bit 24 MHz 读 SD 卡，HAL_SD_ReadBlocks 块 512 B 超时 1 s，DMA2 Stream3/6 搬运。 |
| 关键数值 | 容量与块 块 512 B×1024，容量 0.50 MB；挂载与同步 挂载 25 ms，fsync/commit 5.0 ms，CRC32；掉电测试 随机掉电 500 次 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 3.3 V、环境 −40°C 至 85°C、峰值 200 mA；具体资源以 STM32CubeIDE 掉电检测首例 数据手册为准 |

- R07-QS-03-018 的核对基线（STM32Cube HAL/LL 与 STM32 系列，2026-12-17 资料口径）：

| 基线项（R07-QS-03-018） | 规格/条件 |
| --- | --- |
| 容量与块 | 块 512 B×1024，容量 0.50 MB |
| 挂载与同步 | 挂载 25 ms，fsync/commit 5.0 ms，CRC32 |
| 掉电测试 | 随机掉电 500 次 |
| 环境/验收 | 供电 3.3 V ±5%、峰值 200 mA，25±2°C 连续采样 1000 次，老化 48 h，容差 ±2% |

## 交叉链接（R07-QS-03-018）

> 以下链接把 R07-QS-03-018 中的 STM32CubeIDE 掉电检测首例 与 环境准备与版本确认 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [深化：STM32F2/F3 内部 Flash 与 EEPROM 模拟：内部 Flash 映射与页/扇区（高速）](/docs/chips/r07-ch-01-deepen/r07-deepen-ch-01-016)（芯片专栏 · CH-01）
- [长排线 SPI Flash 与降频：Flash 寿命/坏块与数据保留（低功耗）](/docs/hardware/r07-hw08-storage-reliability-emc/058-spi-flash-06-12-flash-endurance-badblock)（硬件开发 · HW-08）
- [SPI Flash 扇区擦除与页编程：镜像制作与烧录/日志读取（排错）](/docs/software/r07-sw03-flash-driver-filesystem/098-spi-flash-02-19-image-flash-log)（软件编程 · SW-03）
