# 第 25 轮复核记录（门禁 / 六项检查 / 构建 / 抽查）

- 复核时间：2026-12-14
- 复核工作区：`D:\项目\study_wiki-worktrees\kettu-session-c92b70-11bf5813`（分支 `kettu/session-c92b70`）
- 复核对象：`d3b8b7e`（V）、`84e59df`（E1）、`e45b62d`（E2），合并后 `f4e42ce`；基线 `522fb30`（第 23 轮台账回写，origin/main）
- 结论：**通过**。11/11 条任务完成；三支写作分支已全部合入，无合并冲突。

## 1. 门禁

```
node _ops/pipeline.mjs gate --round _ops/rounds/round-025.json --strict
→ gate: 11 页，错误 0，告警 0     [exit=0]
```

## 2. 来源校验

```
node _ops/pipeline.mjs sources --round _ops/rounds/round-025.json
→ sources: 11 页，57 个 URL；失败 0 / 57     [exit=0]
```

抽查三页单独验链：

| 页面 | URL | 结果 |
| --- | --- | --- |
| `docs/software/cpp/build-03.mdx` | 9 | 9/9 200（GCC Warning/Instrumentation、C++ Core Guidelines） |
| `docs/course/l2-programming-model/partition-ota.mdx` | 5 | 5/5 200（ESP-IDF OTA 与 esp_https_ota、esp_delta_ota） |
| `docs/software/ble-mesh/01-provisioning.mdx` | 8 | 8/8 200（Bluetooth 规范 HTML、Assigned Numbers、bluez meshctl） |

## 3. 六项固定检查（全部 exit 0）

| 检查 | 结果 |
| --- | --- |
| `check_sidebar.js` | OK（补 BLE Mesh 栏目后复跑仍 OK） |
| `check_docid.py` | 745 文件 id 与文件名一致 |
| `check_jsx_safe.py` | OK（无参 20 文件） |
| `check_links.py` | 所有相对链接有效 |
| `check_mdx_all.py` | 745 文件 0 问题 |
| `check_frontmatter.py` | 745 文件 0 问题 |

## 4. 构建

```
npm run build → [SUCCESS]，exit 0，postbuild OK
build/**/index.html = 747（第 24 轮 744，+3；验收预期 ≥747）
docs 下 .mdx = 745（742 → 745）
```

三个新页均产出：`build/docs/software/ble-mesh/{index,01-provisioning,02-models}/index.html`。

## 5. sidebars.ts（本步职责内已补齐，附锚点说明）

按 `sidebar_notes` 插入「BLE Mesh（3 篇）」。note 又写「在 Matter 与 Thread 之后、嵌入式 Rust 之前」——实际顺序是 Rust → DSP → 软件架构 → Matter/Thread（第 11/15/21/24 轮依次追加），Rust 在最前，两个锚点无法同时满足；以「Matter 与 Thread 之后」为准，放在 `softwareSidebar` 末尾。doc id 按 note 原文并核对 frontmatter（`01-provisioning` / `02-models`）。

**这已是第三轮出现同一类锚点歧义**（第 21、24、25 轮）。建议选页步骤写 `sidebar_notes` 时改用一个必然唯一的锚点，例如「放在 `softwareSidebar` 末尾」或「放在 label 为 X 的分类之后」，不要用「A 之后、B 之前」这种依赖顺序的表述。

## 6. 抽查三页

| 页面 | 行数（非空） | mermaid | 表格行 | 代码语言 | 参考资料 | 结论 |
| --- | --- | --- | --- | --- | --- | --- |
| `docs/software/cpp/build-03.mdx`（V） | 332 | 1 | 64 | bash/cpp/mermaid/text/yaml | 9 条 | 通过 |
| `docs/course/l2-programming-model/partition-ota.mdx`（E1） | 307 | 1 | 95 | bash/c/cmake/csv/kconfig/mermaid | 5 条 | 通过 |
| `docs/software/ble-mesh/01-provisioning.mdx`（E2） | 408 | 2 | 94 | bash/c/ini/mermaid/python/text | 16 条 | 通过 |

- **BLE Mesh 配网页的协议常量正确**：AD 类型 `0x29`（Mesh Provisioning Service Data）、Provisioning 服务 UUID `0x1827`、Proxy 服务 `0x1828`、Unicast 地址范围 `0x0001`～`0x7FFF`，与 Mesh Profile 规范一致；页面还把「PB-GATT 与 Proxy 是两件事」单独写成提示，解释了「配网成功但过一会儿控制不了」的常见现象。
- **partition-ota 页**：95 行表格覆盖 `ota_0`/`ota_1`/`otadata` 布局与切换，5 条来源为 ESP-IDF 官方 OTA 文档与 esp_delta_ota 组件。
- **build-03 页**：本轮 V 继续修警告与检测相关细节，来源为 GCC 官方选项页与 C++ Core Guidelines。
- E1 三页非空 345 / 300 / 307（component-cmake 略超目标 340，在硬上限 450 内）；E2 三页 77 / 408 / 376，符合 300～420 口径。

## 7. Q 任务：软件首页加 BLE Mesh 入口，由 E2 执行

`docs/software/index.mdx` 正文 `./ble-mesh/` 链接 2 处；产物 `build/docs/software/index.html` 里 `href=/docs/software/ble-mesh/` 3 处（正文入口 + 下一步 + 侧边栏）、「BLE Mesh」4 处。

## 8. 完整性

- 本轮 diff 只含 11 个任务页 + `_ops/rounds` + `sidebars.ts`（本步所加）；无删页改名；`scripts/` 无改动。
