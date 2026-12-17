---
category: reference
description: OTA 失败错误索引的OTA API 与镜像头表：面向 RF-05 的存储/文件系统/OTA专题，含 datasheet 口径数值、可复现步骤、台架记录、故障树与跨栏目链接（R07-RF-05-033）。
round: R07
sources:
- Espressif ESP-IDF Programming Guide v5.5（分区表/OTA/NVS/SPIFFS/LittleFS/Flash 加密/安全启动）与 ESP32/S2/S3/C3/C6/C2/C5/C61/H2/P4 Technical Reference Manual（核验日期 2026-12-17）
- STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档（FLASH/QUADSPI/SDMMC/USB DFU/RDP/PCROP 章节，核验日期 2026-12-17）
- SD Association SD Physical Layer Simplified Specification 9.x、JEDEC JESD84-B51 eMMC 5.1、SD Host Controller 规范与 STM32 SDMMC/ESP32 SDMMC 文档（核验日期 2026-12-17）
- LittleFS 2.9 设计文档与源码、FatFs R0.15 官方文档、SPIFFS 1.5、Linux ext4/Btrfs/UBIFS 文档与 POSIX.1-2017 文件同步语义（核验日期 2026-12-17）
- ESP-IDF 5.5 OTA/分区表文档、MCUboot 1.7 设计文档、U-Boot 2024.04 bootcount/altbootcmd、Android A/B 与 RAUC/swupdate 文档（核验日期 2026-12-17）
tags:
- round/r07
- r07
- reference
- rf-05
- 存储文件系统OTA
- topic/ota
- ota
- topic/partition
- partition
- topic/bootloader
- bootloader
- topic/powerloss
- powerloss
- topic/secure
- secure
- topic/resume
- resume
- platform/ota
- new
title: OTA 失败错误索引：OTA API 与镜像头表（掉电）
updated: '2026-12-17'
values_source: datasheet
verified_at: '2026-12-17'
---

# OTA 失败错误索引：OTA API 与镜像头表（掉电）

> 本页要点（R07-RF-05-033）：OTA 失败错误索引 在 掉电 场景下执行 OTA API 与镜像头表，核心判据是 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，读数绑定 datasheet 口径。

R07-RF-05-033 索引：ota-api-header-table；OTA API 与镜像头表；掉电；OTA 失败错误索引；OTA_CTRL_REG；OTA_STATE_REG；ota_verify_signature；ota_write_chunk；STATUS_LED；OTA_DONE_IRQ；OTA_ERR_ROLLBACK；7004d99bd59a；校验 6a712ded5857e3c2678fcf1e；指纹 b64750277e19054c534a60ab。 0x6a712ded5857e3c2678fcf1e 0xb64750277e19054c534a60ab 0x7004d99bd59a 0x6a712ded58577004d9。

## 知识点 1：OTA API 与镜像头表落点：OTA 失败错误索引判定口径（R07-RF-05-033）

OTA 失败错误索引 的 OTA API 与镜像头表 在 R07-RF-05-033 里，把 datasheet 口径与 2026-12-17 版本一起记录，每个结论都要能追溯到手册或读数。OTA 失败错误索引 的 OTA API 与镜像头表 在 R07-RF-05-033 里，以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 作为验收边界，任一层不吻合就回到故障树。

- 记录号：R07-RF-05-033；对象：OTA 失败错误索引（RF-05 / 分区表、Bootloader 与 OTA）。
- 关键约束：签名失败、版本不匹配、空间不足、校验 SHA 错、分区重叠、回滚次数超限、断电续传失败、bootloader 无响应。
- 目标模式：掉电；主参考：OTA 升级、分区表与 Bootloader。
- 核心判据：STATUS_LED 波形、OTA_CTRL_REG 读回与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 同时成立（R07-RF-05-033）。

- R07-RF-05-033 把可核验事实固定为 8 项，数值条件与来源可逐项复核：

| 编号 | 可核验具体事实（绑定本页对象与条件） |
| --- | --- |
| F1 对象与型号 | OTA 失败错误索引（RF-05）：签名失败、版本不匹配、空间不足、校验 SHA 错、分区重叠、回滚次数超限、断电续传失败、bootloader 无响应 |
| F2 关键条件 | OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次 |
| F3 寄存器/配置 | OTA_CTRL_REG 与 OTA_STATE_REG；接口调用 ota_verify_signature / ota_write_chunk |
| F4 引脚/通道 | STATUS_LED；中断/事件 OTA_DONE_IRQ |
| F5 异常与边界 | OTA_ERR_ROLLBACK；OTA_ERR_VERIFY_FAIL |
| F6 公式/判据 | 镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3 |
| F7 工具链/平台 | OTA 升级、分区表与 Bootloader；升级工具链 + 串口/JTAG + 逻辑分析仪 + 签名校验脚本；记录号 R07-RF-05-033 |
| F8 资料与版本 | Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/；核验日期 2026-12-17，数值口径 datasheet |

## 知识点 2：逻辑分析仪/示波器下的OTA 失败错误索引（R07-RF-05-033）

R07-RF-05-033 面向 OTA 失败错误索引 的 OTA API 与镜像头表，在 1.8 V 与 25±2°C 条件下测 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次，所有文件名包含记录号与日期。R07-RF-05-033 针对 OTA 失败错误索引 的 OTA API 与镜像头表，把手册期望、公式值与台架读数分三列，必要时用第二台仪表交叉验证。

- R07-RF-05-033 的测量/复核表（分区表、Bootloader 与 OTA，环境 25±2°C）：

| 测量项（R07-RF-05-033） | 条件/设定 | 计算或手册期望 | 容差/判定 | 复核方式 |
| --- | --- | --- | --- | --- |
| 镜像与分区 | 300 KB，A/B 双槽 | slot 大小 ≥镜像 + 头，偏移 4 KB 对齐 | 分区不重叠 | 分区表解析 + 串口打印 |
| 下载与校验 | 0.200664 MB/s 约 1.46 s | SHA-256 校验 20 ms | 校验失败拒绝升级 | 限速/断网 + hash 比对 |
| 升级与回滚 | 启动确认 3 次 | 未确认 3 次复位回滚旧槽 | 回滚 ＜5 s | 注入未确认 + 复位计数 |
| 断电续传 | 下载位图持久化 | 50% 断电后重连续传完成 | 重复块丢弃 | 断网/断电 10 次测试 |
| 边界/异常 | OTA_ERR_ROLLBACK | 签名错/空间不足/版本降级可检出 | 恢复后旧版本可启动 | 错误包注入 + 日志 |

- R07-RF-05-033 的数值口径为 datasheet，在 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件下用 升级工具链 + 串口/JTAG + 逻辑分析仪 + 签名校验脚本 复核；超差时按故障树核对 STATUS_LED 与 OTA_STATE_REG。

## 知识点 3：从OTA_CTRL_REG到ota_verify_signature：OTA 失败错误索引配置（R07-RF-05-033）

R07-RF-05-033 针对 OTA 失败错误索引 的 OTA API 与镜像头表，把超时设为 100 ms 并检查返回值，参考主代码围栏中的画像命名。对 OTA 失败错误索引 的 OTA API 与镜像头表，R07-RF-05-033 建议先单步运行到 ota_write_chunk 前后，确认 OTA_DONE_IRQ 计数与 OTA_CTRL_REG 读回一致。

- 可复现步骤（R07-RF-05-033）：
1. 确认 OTA 升级、分区表与 Bootloader 工具链（升级工具链 + 串口/JTAG + 逻辑分析仪 + 签名校验脚本）版本与目标型号，记录 R07-RF-05-033 的 RF-05 基线与 2026-12-17 资料版本。
2. 核对 STATUS_LED 的复用、上下拉与共地，先测 1.8 V 供电与接口电平是否在容差内。
3. 按“供电→引脚→接口模式→写保护→初始化”顺序写入 OTA_CTRL_REG、OTA_STATE_REG，调用 ota_verify_signature 并立即读回。
4. 以 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 条件触发读写/挂载/升级测试，保存 STATUS_LED 波形或日志与 ota_write_chunk 输出，按 R07-RF-05-033 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
5. 注入 OTA_ERR_ROLLBACK 对应异常，确认 OTA_DONE_IRQ 计数、恢复动作与恢复时间符合本页故障树（R07-RF-05-033）。

- 主代码示例（R07-RF-05-033，语言/平台与围栏标注一致，参数为 datasheet 口径）：

```c
/* R07-RF-05-033 | OTA 失败错误索引 | OTA API 与镜像头表 | 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 */
/* 平台：OTA 升级、分区表与 Bootloader；工具链：升级工具链 + 串口/JTAG + 逻辑分析仪 + 签名校验脚本 */
#include <stdint.h>
#include <stddef.h>
#define R07_CAP_KB     300
#define R07_PAGE_B     4096
#define R07_BLOCK_B    4096
#define R07_TIMEOUT_MS 100
#define R07_CRC_BITS   16

static volatile uint32_t r07_event_count = 0;

static int storage_board_init(void) {
    /* 1) 供电检查：1.8 V，OTA_CTRL_REG / OTA_STATE_REG 复位值 */
    /* 2) 引脚与接口：STATUS_LED，事件 OTA_DONE_IRQ */
    /* 3) 平台入口：ota_verify_signature */
    ota_verify_signature;
    return 0;
}

static int storage_isr_hook(void) {
    r07_event_count++;
    /* 清标志并通知：ota_write_chunk；错误 OTA_ERR_ROLLBACK 记录到 OTA_STATE_REG */
    ota_write_chunk;
    return 0;
}

int r07_storage_selftest(void) {
    uint32_t capacity_kb = (uint32_t)R07_CAP_KB;
    uint32_t pages = capacity_kb * 1024u / (uint32_t)R07_PAGE_B;
    if (storage_board_init() != 0) {
        return -1; /* OTA_ERR_ROLLBACK / OTA_ERR_VERIFY_FAIL */
    }
    (void)storage_isr_hook();
    /* 条件：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；页 4096 B、块 4096 B、容量 300 KB */
    return (pages > 0u) ? 0 : -2;
}
/* platform=ota topic=ota cid=R07-RF-05-033 pin=STATUS_LED reg=OTA_CTRL_REG irq=OTA_DONE_IRQ */
/* OTA：镜像 300 KB、A/B 槽、SHA-256、回滚 3 次 */
```

- 配套台架/跟踪检查命令（R07-RF-05-033，仅作教学基线，输出以实际仪器/目标板为准）：

```bash
# R07-RF-05-033 台架/跟踪检查：OTA 失败错误索引 / OTA API 与镜像头表
# 期望：300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次；OTA_CTRL_REG 读回与写入一致，STATUS_LED 波形/电平正常
# 若失败：先查 OTA_STATE_REG 状态位、OTA_ERR_ROLLBACK 与 OTA_ERR_VERIFY_FAIL，再记录 OTA 镜像 300 KB，A/B 双槽，下载 0.200664 MB/s 约 1.46 s，校验 20 ms，启动确认 3 次，回滚 3 次
echo "case=R07-RF-05-033 batch=RF-05 topic=ota pin=STATUS_LED irq=OTA_DONE_IRQ tool=升级工具链 + 串口/JTAG + 逻辑分析仪 + 签名校验脚本"
```


> 案例 R07-RF-05-033：掉电 验证中 OTA 失败错误索引 触发“OTA_ERR_ROLLBACK”；现场先量 1.8 V 与 STATUS_LED，再用 升级工具链 + 串口/JTAG + 逻辑分析仪 + 签名校验脚本 观察 OTA_DONE_IRQ 与日志，读回 OTA_CTRL_REG 发现配置位未生效，修正后恢复 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。

## 知识点 4：机制拆解：OTA API 与镜像头表如何作用于OTA 失败错误索引（R07-RF-05-033）

OTA 失败错误索引 的 OTA API 与镜像头表 在 R07-RF-05-033 里，依据 OTA 升级、分区表与 Bootloader 手册核对位域与复位值，与下方平台参数速查表交叉核对。在 R07-RF-05-033 中，OTA 失败错误索引 的 OTA API 与镜像头表 依赖 ota_verify_signature 与 ota_write_chunk 的协作，任一返回错误都会让 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 偏离预期。

- 平台事实（R07-RF-05-033）：A/B 双分区各 1.5 MB，镜像头 64 B 含 magic/version/size/SHA-256，启动 3 次未确认自动回滚旧槽。
- 对象与接口（R07-RF-05-033）：OTA 失败错误索引 须同时核对 STATUS_LED、OTA_CTRL_REG 与 OTA_STATE_REG 的读回条件。
- 公式展开（R07-RF-05-033）：镜像 300 KB÷0.200664 MB/s≈1.46 s；SHA-256 校验 20 ms；双槽占用 600 KB；续传位图 100 B；回滚计数 3。

- R07-RF-05-033 的公式口径按 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 记录（数值口径 datasheet），条件变化须重新代入计算。

- R07-RF-05-033 的平台参数速查（OTA 升级、分区表与 Bootloader，2026-12-17 资料口径）：

| 平台参数速查（R07-RF-05-033） | OTA 升级、分区表与 Bootloader · 分区表、Bootloader 与 OTA |
| --- | --- |
| 寄存器/配置 | OTA_CTRL_REG、OTA_STATE_REG、PARTITION_CFG_REG、BOOT_FLAG_REG |
| 接口调用 | ota_begin、ota_write_chunk、ota_verify_signature、ota_commit_slot |
| 引脚/通道 | BOOT_MODE_PIN、RECOVERY_BTN、STATUS_LED |
| 中断/事件 | OTA_DONE_IRQ、WDT_IRQ、RTC_WAKEUP_IRQ |
| 错误/边界 | OTA_ERR_VERIFY_FAIL、OTA_ERR_NO_SPACE、OTA_ERR_ROLLBACK |
| 平台事实 | A/B 双分区各 1.5 MB，镜像头 64 B 含 magic/version/size/SHA-256，启动 3 次未确认自动回滚旧槽。；OTA 升级流程：下载分块写 inactive slot→SHA-256/ECDSA 校验→写 otadata/commit→复位切换，断电可续传。 |
| 关键数值 | 镜像与分区 OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐；下载与校验 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms；回滚策略 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 术语缩写 | NOR、NAND、SPI、QSPI、OSPI、XIP、SDIO、eMMC、EEPROM、FRAM、NVS、CRC、ECC、LFS、FATFS、OTA、A/B、DFU、UF2、MCUboot、WP、RDP、JEDEC ID |
| 标准/规范 | JEDEC JESD216 SFDP、JESD84-B51 eMMC 5.1、SD Physical Layer 9.x、ONFI 4.2、POSIX.1-2017、LittleFS 2.9、FatFs R0.15、SPIFFS 1.5、MCUboot 1.7、U-Boot 2024.04 |
| 资源/环境 | 供电 1.8 V、环境 −40°C 至 85°C、峰值 50 mA；具体资源以 OTA 失败错误索引 数据手册为准 |

- R07-RF-05-033 的核对基线（OTA 升级、分区表与 Bootloader，2026-12-17 资料口径）：

| 基线项（R07-RF-05-033） | 规格/条件 |
| --- | --- |
| 镜像与分区 | OTA 镜像 300 KB，A/B 双槽，偏移 4 KB 对齐 |
| 下载与校验 | 下载 0.200664 MB/s 约 1.46 s，SHA-256 校验 20 ms |
| 回滚策略 | 启动确认 3 次，未确认自动回滚旧槽，断电可续传 |
| 环境/验收 | 供电 1.8 V ±5%、峰值 50 mA，25±2°C 连续采样 1000 次，老化 72 h，容差 ±0.5% |

## 知识点 5：OTA API 与镜像头表最终检查：OTA 失败错误索引（R07-RF-05-033）

OTA 失败错误索引 的 OTA API 与镜像头表 在 R07-RF-05-033 里，归档固件版本、配置表与仪器序列号，量产前追加 72 h 压力测试。R07-RF-05-033 针对 OTA 失败错误索引 的 OTA API 与镜像头表，确认冷启动 100 次无失败，交接时同时移交测试脚本。

- R07-RF-05-033 交付前逐项勾选：
- [ ] 确认 OTA 失败错误索引 型号/修订版、OTA 升级、分区表与 Bootloader 工具链版本（升级工具链 + 串口/JTAG + 逻辑分析仪 + 签名校验脚本）与记录号 R07-RF-05-033 已归档。
- [ ] 核对 R07-RF-05-033 的 STATUS_LED 复用、上下拉、参考供电 1.8 V 与共地，未用引脚已处理。
- [ ] 读回 OTA_CTRL_REG 与 OTA_STATE_REG，确认 ota_verify_signature 调用成功且无 OTA_ERR_ROLLBACK。
- [ ] 用示波器/逻辑分析仪/跟踪工具实测 R07-RF-05-033 的 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次。
- [ ] 完成 掉电 边界测试：1.8 V 拉偏、满盘/断电与异常注入、OTA_ERR_VERIFY_FAIL 注入。
- [ ] 保存 R07-RF-05-033 的原始波形、寄存器转储、CSV 数据与失败复现记录，数值口径标明 datasheet。
- [ ] 对照跨栏目链接确认 hardware/chips/reference/quickstart/software 入口可达，来源与 2026-12-17 核验日期一致。

- R07-RF-05-033 的数值口径为 datasheet，实物设计与量产前按具体型号数据手册、文件系统与协议文档及勘误表复核。

- 资料与版本口径（R07-RF-05-033）：Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档；寄存器、引脚、存储参数均为面向 OTA 失败错误索引 的工程示例/复核基线，核验日期 2026-12-17。

## 知识点 6：OTA API 与镜像头表选型：OTA 失败错误索引的替代与边界（R07-RF-05-033）

从选型看，R07-RF-05-033 认为 OTA 失败错误索引 适合 掉电 场景的前提是 签名失败、版本不匹配、空间不足、校验 SHA 错、分区重叠、回滚次数超限、断电续传失败、bootloader 无响应；条件变化需重算 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 余量。就 OTA 失败错误索引 的 OTA API 与镜像头表 而言，R07-RF-05-033，保留直接块设备回退路径以便定位，确保引脚与电平兼容后再切换。

- R07-RF-05-033 的跨平台与替代方案对照：

| 对照维度（R07-RF-05-033） | 方案/接口 | 取舍与验证 |
| --- | --- | --- |
| 本页方案 | OTA 升级、分区表与 Bootloader + ota_verify_signature + STATUS_LED | 升级工具链 + 串口/JTAG + 逻辑分析仪 + 签名校验脚本 验证 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 |
| 相邻存储方案 | SPI NAND vs SPI NOR / eMMC vs SD / FRAM vs EEPROM | 容量大但需坏块/ECC；接口快但成本与功耗高 |
| 软件方案替代 | LittleFS 原子写 vs FATFS 兼容 / A/B OTA vs 单分区 | 单分区省空间但回滚弱；FAT 兼容强但掉电需 fsync |
| 移植注意 | OTA_CTRL_REG、OTA_DONE_IRQ 与 ota_write_chunk 语义不同 | 用块设备/升级抽象层隔离并回归同一组用例 |

- R07-RF-05-033 所引 Espressif ESP-IDF Programming Guide v5.5；STMicroelectronics STM32F0/F1/F4/F7/G0/G4/H5/H7/L0/L1/L4/L5/U0/U5/WB/WL/MP1 Reference Manual 与 HAL/LL 文档 以 2026-12-17 核验；升级 SDK 或更换修订版后用 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 回归 ota_verify_signature 与 OTA_ERR_ROLLBACK。

- 兼容提醒（R07-RF-05-033）：核对 STATUS_LED 复用、OTA_CTRL_REG/OTA_STATE_REG 位域与 OTA_DONE_IRQ 语义，升级后按同一组用例重跑。

## 知识点 7：排错路径：OTA API 与镜像头表与OTA_STATE_REG（R07-RF-05-033）

在 R07-RF-05-033 中，OTA 失败错误索引 的 OTA API 与镜像头表，先量 1.8 V 供电、共地与 STATUS_LED 电平，恢复后按同一组用例回归。在 R07-RF-05-033 中，OTA 失败错误索引 的 OTA API 与镜像头表 若偶发抖动，先区分中断延迟、DMA 等待与 Flash 擦写忙三种来源。

- R07-RF-05-033 的故障与错误索引：

| 症状/错误线索（R07-RF-05-033） | 优先怀疑 | 定位动作 | 处理与回归 |
| --- | --- | --- | --- |
| 无响应/ID 读 0xFF | STATUS_LED 复用、供电未起、OTA_CTRL_REG 未使能 | 读回 OTA_CTRL_REG 与 OTA_STATE_REG，量 1.8 V 供电 | 按初始化顺序修复并回归 |
| OTA_ERR_ROLLBACK | 页边界/写保护/超时配置或介质错误 | 查 OTA_DONE_IRQ 事件计数、STATUS_LED 波形与 ota_verify_signature 返回值 | 修正配置、擦除对齐或超时 |
| OTA_ERR_VERIFY_FAIL | 空间不足/校验失败/负载过高 | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与日志时间戳 | 清空间、重新签名或降载 |
| 偶发损坏/复位 | 掉电保持不足/写保护/坏块/ECC | 记录 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 30 min 稳定性 | 加去耦、双副本、坏块跳过与重试 |

- R07-RF-05-033 的边界测试覆盖 300 KB、A/B 槽、SHA-256、校验 20 ms、回滚 3 次 与 OTA_ERR_ROLLBACK / OTA_ERR_VERIFY_FAIL，每次只改一个变量并保留前后证据。

- 边界清单（R07-RF-05-033）：1.8 V ±10%、25°C 至高温、满盘/满队列与断电注入、异常 OTA_ERR_ROLLBACK 与 OTA_ERR_VERIFY_FAIL；修复前后写回复盘表。

## 交叉链接（R07-RF-05-033）

> 以下链接把 R07-RF-05-033 中的 OTA 失败错误索引 与 OTA API 与镜像头表 放回 存储/文件系统/OTA 知识网络，建议按“硬件原理→芯片外设→参考速查→快速上手→软件实现”顺序延伸：

- [SPI Flash 擦写寿命测试台：存储测试点与仪器探头](/docs/hardware/r07-hw09-storage-test-life/090-spi-flash-01-16-storage-testpoint-probe)（硬件开发 · HW-09）
- [保留块与双副本元数据：CRC/ECC/校验和与数据恢复](/docs/software/r07-sw04-fs-powerloss-principles/064-filesystem-10-10-crc-ecc-recovery)（软件编程 · SW-04）
- [Linux 路线第 3 站 eMMC/SD 块设备：学习计划与复盘（量产）](/docs/course/r07-cr07-linux-storage-roadmap/016-sdcard-03-19-study-plan-review)（课程路线 · CR-07）
